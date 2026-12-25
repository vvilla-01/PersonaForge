// Exercise the production syscall filter in a disposable, unprivileged process.
#define main personaforge_main
#include "../launcher.c"
#undef main
#include <sys/syscall.h>

#define CHECK(condition) do { if (!(condition)) return __LINE__; } while (0)
#define BLOCKED(call) CHECK((call) == -1 && errno == EPERM)

int main(void)
{
    CHECK(prctl(PR_SET_DUMPABLE, 0L) == 0);
    CHECK(prctl(PR_SET_NO_NEW_PRIVS, 1L, 0L, 0L, 0L) == 0);
    CHECK(restrict_syscalls());
    CHECK(prctl(PR_GET_NO_NEW_PRIVS, 0L, 0L, 0L, 0L) == 1);
    CHECK(prctl(PR_GET_SECCOMP) == 2);
    BLOCKED(prctl(PR_SET_DUMPABLE, 1L));
    CHECK(prctl(PR_GET_DUMPABLE) == 0);
    BLOCKED(socket(AF_INET, SOCK_STREAM, 0));
    BLOCKED(socket(AF_INET6, SOCK_DGRAM, 0));
    BLOCKED(socket(AF_INET, SOCK_DGRAM, 0));
    BLOCKED(socket(AF_INET6, SOCK_STREAM, 0));
    BLOCKED(socket(AF_UNIX, SOCK_STREAM, 0));
    BLOCKED(socket(AF_NETLINK, SOCK_RAW, 0));
    BLOCKED(connect(-1, NULL, 0));
    BLOCKED(bind(-1, NULL, 0));
    BLOCKED(listen(-1, 0));
    BLOCKED(accept(-1, NULL, NULL));
    BLOCKED(syscall(SYS_io_uring_setup, 0, NULL));
    BLOCKED(syscall(SYS_execve, "/nonexistent", NULL, NULL));
    BLOCKED(syscall(SYS_execveat, -1, "", NULL, NULL, 0));
    BLOCKED(syscall(SYS_ptrace, -1, -1, 0, 0));
    int pair[2];
    CHECK(!socketpair(AF_UNIX, SOCK_STREAM, 0, pair));
    CHECK(write(pair[0], "A", 1) == 1);
    char c;
    CHECK(read(pair[1], &c, 1) == 1 && c == 'A');
    return 0;
}
