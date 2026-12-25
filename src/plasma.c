// Read one presentation hint in a separate, read-only SELinux domain.
// No Qt, D-Bus, child process, configuration imports, or persistent watchers.
#define _GNU_SOURCE
#include <fcntl.h>
#include <limits.h>
#include <linux/magic.h>
#include <linux/openat2.h>
#include <selinux/selinux.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/prctl.h>
#include <sys/resource.h>
#include <sys/stat.h>
#include <sys/syscall.h>
#include <sys/vfs.h>
#include <unistd.h>

enum { UNKNOWN = -1, LIGHT, DARK };

static bool confined(void)
{
    char *label = NULL;
    struct av_decision decision = {0};
    if (security_getenforce() != 1 || getcon_raw(&label) != 0)
        return false;
    security_class_t cls = string_to_security_class("process");
    bool ok = strstr(label, ":personaforge_theme_t:") != NULL && cls &&
        security_compute_av_flags_raw(label, label, cls, 0, &decision) == 0 &&
        !(decision.flags & SELINUX_AVD_FLAGS_PERMISSIVE);
    freecon(label);
    return ok;
}

static int parse(char *contents, int kde)
{
    const char *section = kde ? "[Colors:Window]" : "[Settings]";
    int active = 0;
    for (char *line; (line = strsep(&contents, "\n")); ) {
        line[strcspn(line, "\r")] = 0;
        if (*line == '[')
            active = !strcmp(line, section);
        if (!active)
            continue;
        if (!kde) {
            if (!strcmp(line, "gtk-application-prefer-dark-theme=true"))
                return DARK;
            if (!strcmp(line, "gtk-application-prefer-dark-theme=false"))
                return LIGHT;
        } else {
            // KDE stores the window background as three decimal bytes.
            unsigned r, g, b;
            char tail;
            if (sscanf(line, "BackgroundNormal=%3u,%3u,%3u%c", &r, &g, &b, &tail) == 3
                && r <= 255 && g <= 255 && b <= 255)
                return (299*r + 587*g + 114*b < 128000) ? DARK : LIGHT;
        }
    }
    return UNKNOWN;
}

// Walk only fixed paths. Reject symlinks, mount crossings, shared writable
// entries and files belonging to somebody else. Never read a pipe or device.
static int child(int parent, const char *name, int directory)
{
    struct open_how how = {
        .flags = O_CLOEXEC | (directory ? O_PATH | O_DIRECTORY :
                              O_RDONLY | O_NONBLOCK | O_NOCTTY),
        .resolve = RESOLVE_BENEATH | RESOLVE_NO_SYMLINKS | RESOLVE_NO_XDEV,
    };
    int fd = syscall(SYS_openat2, parent, name, &how, sizeof(how));
    if (fd < 0)
        return -1;
    struct stat st;
    if (fstat(fd, &st) || st.st_uid != getuid() || (st.st_mode & 0022) ||
        (!directory && (!S_ISREG(st.st_mode) || st.st_nlink != 1))) {
        close(fd);
        return -1;
    }
    return fd;
}

static int read_hint(int directory, int kde)
{
    int fd = child(directory, kde ? "kdeglobals" : "settings.ini", 0);
    if (fd < 0)
        return UNKNOWN;
    char data[16385];
    ssize_t n = read(fd, data, sizeof(data));
    close(fd);
    if (n <= 0 || (size_t)n >= sizeof(data) || memchr(data, 0, n))
        return UNKNOWN;
    data[n] = 0;
    return parse(data, kde);
}

static int preference(int home)
{
    int config = child(home, ".config", 1);
    if (config < 0)
        return UNKNOWN;
    int gtk = child(config, "gtk-4.0", 1);
    int hint = UNKNOWN;
    if (gtk >= 0) {
        hint = read_hint(gtk, 0);
        close(gtk);
    }
    if (hint == UNKNOWN)
        hint = read_hint(config, 1);
    close(config);
    return hint;
}

static int plasma(const char *home)
{
    if (strncmp(home, "/home/", 6) || !home[6] || strchr(home + 6, '/') ||
        !strcmp(home + 6, ".") || !strcmp(home + 6, ".."))
        return UNKNOWN;
    int root = open("/home", O_PATH | O_DIRECTORY | O_NOFOLLOW | O_CLOEXEC);
    if (root < 0)
        return UNKNOWN;
    struct statfs fs;
    int hint = UNKNOWN;
    if (!fstatfs(root, &fs) && (fs.f_type == BTRFS_SUPER_MAGIC ||
        fs.f_type == EXT4_SUPER_MAGIC || fs.f_type == XFS_SUPER_MAGIC ||
        fs.f_type == TMPFS_MAGIC)) {
        int dir = child(root, home + 6, 1);
        if (dir >= 0) {
            hint = preference(dir);
            close(dir);
        }
    }
    close(root);
    return hint;
}

int main(void)
{
    umask(0077);
    const char *home = getenv("HOME"), *display = getenv("WAYLAND_DISPLAY");
    if (!getuid() || geteuid() != getuid() || getegid() != getgid() ||
        !home || *home != '/' || strlen(home) >= PATH_MAX ||
        !display || strlen(display) >= 64 || strncmp(display, "wayland-", 8) ||
        !display[8] || strspn(display + 8, "0123456789") != strlen(display + 8))
        return 1;
    char home_env[PATH_MAX + 6], display_env[80];
    snprintf(home_env, sizeof(home_env), "HOME=%s", home);
    snprintf(display_env, sizeof(display_env), "WAYLAND_DISPLAY=%s", display);

    // Drop even inherited standard streams before reading any preferences.
    // The app sets NO_NEW_PRIVS after the second SELinux transition.
    struct rlimit zero = {0, 0};
    if (clearenv() || close_range(0, ~0U, 0) || chdir("/") ||
        open("/dev/null", O_RDWR) != 0 || dup2(0, 1) < 0 || dup2(0, 2) < 0 ||
        setrlimit(RLIMIT_CORE, &zero) || prctl(PR_SET_DUMPABLE, 0L) || !confined())
        return 1;
    int mode = plasma(home_env + sizeof("HOME=") - 1);
    char *env[] = { home_env, display_env, mode == DARK ? "PERSONAFORGE_DARK=1" :
                                           mode == LIGHT ? "PERSONAFORGE_DARK=0" : NULL, NULL };
    char *args[] = { "/usr/bin/personaforge", NULL };
    execve(args[0], args, env);
    return 1;
}
