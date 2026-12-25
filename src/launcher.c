// The installed entry point. No user arguments, plugins, shell or subprocesses.
#define _GNU_SOURCE
#include <dlfcn.h>
#include <errno.h>
#include <fcntl.h>
#include <sched.h>
#include <seccomp.h>
#include <selinux/selinux.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/prctl.h>
#include <sys/resource.h>
#include <sys/socket.h>
#include <sys/stat.h>
#include <sys/un.h>
#include <unistd.h>

static bool confined(void)
{
    char *label = NULL;
    struct av_decision decision = {0};
    if (security_getenforce() != 1 || getcon_raw(&label) != 0)
        return false;
    security_class_t cls = string_to_security_class("process");
    bool ok = strstr(label, ":personaforge_t:") != NULL && cls &&
        security_compute_av_flags_raw(label, label, cls, 0, &decision) == 0 &&
        !(decision.flags & SELINUX_AVD_FLAGS_PERMISSIVE);
    freecon(label);
    return ok;
}

// Preconnect only the user's local Wayland compositor. Neither a caller-supplied
// socket FD nor an arbitrary XDG_RUNTIME_DIR, X display or bus is accepted.
static bool display_setup(void)
{
    const char *name = getenv("WAYLAND_DISPLAY");
    const char *home = getenv("HOME");
    uid_t uid = getuid();
    if (!name || strncmp(name, "wayland-", 8) || !name[8] ||
        strspn(name + 8, "0123456789") != strlen(name + 8) ||
        !home || *home != '/' || uid == 0 || geteuid() != uid)
        return false;

    char runtime[48], number[24];
    struct sockaddr_un address = {.sun_family = AF_UNIX};
    struct stat st;
    snprintf(runtime, sizeof(runtime), "/run/user/%u", uid);
    int size = snprintf(address.sun_path, sizeof(address.sun_path), "%s/%s", runtime, name);
    if (size < 0 || (size_t)size >= sizeof(address.sun_path) ||
        lstat(runtime, &st) || !S_ISDIR(st.st_mode) || st.st_uid != uid || (st.st_mode & 077) ||
        lstat(address.sun_path, &st) || !S_ISSOCK(st.st_mode) || st.st_uid != uid)
        return false;
    int fd = socket(AF_UNIX, SOCK_STREAM | SOCK_CLOEXEC, 0);
    struct ucred peer;
    socklen_t len = sizeof(peer);
    if (fd < 0 || connect(fd, (struct sockaddr *)&address, sizeof(address)) ||
        getsockopt(fd, SOL_SOCKET, SO_PEERCRED, &peer, &len) || peer.uid != uid)
        return false;
    snprintf(number, sizeof(number), "%d", fd);
    // Preserve only a boolean desktop hint. No theme names, paths or CSS.
    const char *hint = getenv("PERSONAFORGE_DARK");
    const char *dark = !hint ? NULL : !strcmp(hint, "1") ? "1" :
                       !strcmp(hint, "0") ? "0" : NULL;
    char *saved_home = strdup(home);
    if (!saved_home || clearenv() || setenv("HOME", saved_home, 1) ||
        setenv("WAYLAND_SOCKET", number, 1) || setenv("XDG_RUNTIME_DIR", runtime, 1))
        return false;
    free(saved_home);
    if (dark && setenv("PERSONAFORGE_DARK", dark, 1))
        return false;
    // Keep GTK on the local, software-rendered backend. Avoid desktop plugins,
    // settings daemons, accessibility buses and user-writable module locations.
    const char *env[][2] = {
        {"LANG", "C.UTF-8"}, {"PATH", "/usr/bin"}, {"GDK_BACKEND", "wayland"},
        {"GSK_RENDERER", "cairo"}, {"GTK_A11Y", "none"}, {"GTK_USE_PORTAL", "0"},
        {"GTK_IM_MODULE", "gtk-im-context-simple"}, {"GSETTINGS_BACKEND", "memory"},
        {"GIO_USE_VFS", "local"}, {"GIO_USE_VOLUME_MONITOR", "unix"},
        {"DBUS_SESSION_BUS_ADDRESS", "disabled:"}, {"XDG_DATA_HOME", "/dev/null"},
        {"XDG_CONFIG_HOME", "/dev/null"}, {"XDG_CACHE_HOME", "/dev/null"},
        {"XDG_DATA_DIRS", "/usr/share"}
    };
    for (size_t i = 0; i < sizeof(env)/sizeof(env[0]); ++i)
        if (setenv(env[i][0], env[i][1], 1))
            return false;
    return true;
}

// Permit local file I/O (scoped further by SELinux), anonymous pipes,
// thread primitives and messaging on the already connected display.
// In particular: no socket(), connect(), io_uring, exec, ptrace or fork.
static bool restrict_syscalls(void)
{
    static const char *const allow[] = {
        "access","arch_prctl","brk","chdir","clock_getres","clock_gettime",
        "clock_nanosleep","close","close_range","dup","dup2","dup3",
        "epoll_create","epoll_create1","epoll_ctl","epoll_pwait","epoll_pwait2",
        "epoll_wait","eventfd","eventfd2","exit","exit_group","faccessat","faccessat2",
        "fchmod","fchmodat","fchmodat2","fcntl","fdatasync","flock","fstat","fstatfs",
        "fsync","ftruncate","futex","futex_waitv","getcpu","getcwd","getdents64",
        "getegid","geteuid","getgid","getgroups","getpeername","getpid","getppid",
        "getrandom","getresgid","getresuid","getrlimit","getrusage","getsockname",
        "getsockopt","gettid","gettimeofday","getuid","inotify_add_watch",
        "inotify_init1","inotify_rm_watch","ioctl","link","linkat","lseek","lstat",
        "madvise","memfd_create","mkdir","mkdirat","mmap","mprotect","mremap",
        "munmap","nanosleep","newfstatat","open","openat","openat2","pipe","pipe2",
        "poll","ppoll","pread64","prlimit64","pselect6","pwrite64",
        "read","readlink","readlinkat","readv","recvfrom","recvmsg","rename",
        "renameat","renameat2","restart_syscall","rseq","rt_sigaction","rt_sigprocmask",
        "rt_sigreturn","sched_getaffinity","sched_yield","select","sendmsg","sendto",
        "set_robust_list","set_tid_address","setsockopt","shutdown","sigaltstack",
        "stat","statfs","statx","sysinfo","time","timerfd_create","timerfd_settime",
        "umask","uname","unlink","unlinkat","write","writev"
    };
    scmp_filter_ctx filter = seccomp_init(SCMP_ACT_ERRNO(EPERM));
    if (!filter)
        return false;
    bool ok = false;
    for (size_t i = 0; i < sizeof(allow)/sizeof(allow[0]); ++i) {
        int nr = seccomp_syscall_resolve_name(allow[i]);
        if (nr >= 0 && seccomp_rule_add(filter, SCMP_ACT_ALLOW, nr, 0))
            goto out;
    }
    // GTK names its threads. Never allow the embedded runtime to re-enable
    // dumping or change other process controls after startup.
    const unsigned int controls[] = {
        PR_SET_NAME, PR_GET_NAME, PR_GET_DUMPABLE, PR_GET_NO_NEW_PRIVS, PR_GET_SECCOMP
    };
    for (size_t i = 0; i < sizeof(controls)/sizeof(controls[0]); ++i)
        if (seccomp_rule_add(filter, SCMP_ACT_ALLOW, SCMP_SYS(prctl), 1,
                             SCMP_A0(SCMP_CMP_EQ, controls[i])))
            goto out;
    // glibc falls back to clone on ENOSYS. Only allow threads, never processes.
    ok = !seccomp_rule_add(filter, SCMP_ACT_ERRNO(ENOSYS), SCMP_SYS(clone3), 0) &&
        !seccomp_rule_add(filter, SCMP_ACT_ALLOW, SCMP_SYS(clone), 1,
                         SCMP_A0(SCMP_CMP_MASKED_EQ, CLONE_THREAD, CLONE_THREAD)) &&
        !seccomp_rule_add(filter, SCMP_ACT_ALLOW, SCMP_SYS(socketpair), 1,
                         SCMP_A0(SCMP_CMP_EQ, AF_UNIX)) &&
        !seccomp_load(filter);
out:
    seccomp_release(filter);
    return ok;
}

static int launch(void)
{
    // Fedora's stable ABI shim loads the distribution's matching interpreter.
    void *lib = dlopen("libpython3.so", RTLD_NOW | RTLD_GLOBAL);
    int (*python_main)(int, char **) = lib ? dlsym(lib, "Py_BytesMain") : NULL;
    if (!python_main)
        return 1;
    char *argv[] = {
        "/usr/bin/python3", "-I", "-B", "-S", "-c",
        "import sys\n"
        "ver = 'python%d.%d' % sys.version_info[:2]\n"
        "sys.path[:0] = ['/usr/share/personaforge', '/usr/lib64/' + ver + '/site-packages',"
        " '/usr/lib/' + ver + '/site-packages']\n"
        "from personaforge.app import run\n"
        "run()\n", NULL
    };
    return python_main(6, argv);
}

int main(void)
{
    umask(0077);
    if (!confined()) {
        fputs("PersonaForge requires the installed personaforge_t SELinux policy in enforcing mode.\n", stderr);
        return 1;
    }
    struct rlimit zero = {0, 0};
    if (close_range(3, ~0U, 0) || chdir("/") || setrlimit(RLIMIT_CORE, &zero) ||
        prctl(PR_SET_DUMPABLE, 0L) || prctl(PR_SET_NO_NEW_PRIVS, 1L, 0L, 0L, 0L))
        return 1;
    int null_fd = open("/dev/null", O_RDWR);
    if (null_fd < 0 || dup2(null_fd, 0) < 0 || dup2(null_fd, 1) < 0)
        return 1;
    if (null_fd > 2)
        close(null_fd);
    if (!display_setup()) {
        fputs("PersonaForge requires a local Wayland session.\n", stderr);
        return 1;
    }
    if (dup2(0, 2) < 0 || !restrict_syscalls())
        return 1;
    return launch();
}
