"""Apply one-way operating-system limits in a dedicated Linux reader process."""

import ctypes
import errno
import resource

# libseccomp's public action encoding and thread synchronisation attribute.
_ALLOW = 0x7FFF0000
_DENY = 0x00050000 | errno.EPERM
_TSYNC = 4


def restrict_reader_process():
    """Deny new network access and cap virtual memory for this process only."""
    try:
        library = ctypes.CDLL("libseccomp.so.2")
    except OSError:
        raise RuntimeError("reader-network-guard-unavailable") from None
    library.seccomp_init.argtypes = [ctypes.c_uint32]
    library.seccomp_init.restype = ctypes.c_void_p
    library.seccomp_syscall_resolve_name.argtypes = [ctypes.c_char_p]
    library.seccomp_rule_add.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_int, ctypes.c_uint]
    library.seccomp_attr_set.argtypes = [ctypes.c_void_p, ctypes.c_uint, ctypes.c_uint32]
    library.seccomp_load.argtypes = [ctypes.c_void_p]
    library.seccomp_release.argtypes = [ctypes.c_void_p]
    context = library.seccomp_init(_ALLOW)
    if not context:
        raise RuntimeError("reader-network-guard-init")
    try:
        if library.seccomp_attr_set(context, _TSYNC, 1) != 0:
            raise RuntimeError("reader-network-guard-sync")
        for operation in (b"socket", b"socketpair", b"connect", b"sendto", b"sendmsg", b"sendmmsg"):
            number = library.seccomp_syscall_resolve_name(operation)
            if number < 0 or library.seccomp_rule_add(context, _DENY, number, 0) != 0:
                raise RuntimeError("reader-network-guard-rule")
        if library.seccomp_load(context) != 0:
            raise RuntimeError("reader-network-guard-load")
    finally:
        library.seccomp_release(context)
    existing, hard = resource.getrlimit(resource.RLIMIT_AS)
    desired = 6 * 1024**3
    limit = min(value for value in (existing, hard, desired) if value != resource.RLIM_INFINITY)
    resource.setrlimit(resource.RLIMIT_AS, (limit, limit))
