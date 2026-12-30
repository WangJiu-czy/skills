"""Remove disposable Codex caches after one isolated, foreground trial (POSIX)."""
import fcntl
import os
import stat
from contextlib import contextmanager
from functools import wraps
from pathlib import Path

# Never sweep home, plugins, cache, session data or databases wholesale.
_TARGETS = (("plugins", "cache"), ("cache", "codex_apps_tools"),
            ("cache", "codex_apps_server_info"), (None, "models_cache.json"))


@contextmanager
def _directory(name, parent=None):
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    fd = os.open(name, flags, dir_fd=parent)
    try:
        info = os.fstat(fd)
        if info.st_uid != os.getuid() or (
                parent is not None and info.st_dev != os.fstat(parent).st_dev):
            raise ValueError("Foreign directory in trial")
        yield fd
    finally:
        os.close(fd)


def _remove(parent, name, *, directory=None):
    # Anchor every operation to an open directory. Never follow a substituted link.
    mode = os.stat(name, dir_fd=parent, follow_symlinks=False).st_mode
    if stat.S_ISDIR(mode) and directory is not False:
        with _directory(name, parent) as child:
            for item in os.listdir(child):
                _remove(child, item)
        os.rmdir(name, dir_fd=parent)
    elif stat.S_ISREG(mode) and directory is not True:
        os.unlink(name, dir_fd=parent)
    else:
        raise ValueError("Unexpected type or link in disposable trial cache")


def _targets(root):
    for parent, name in _TARGETS:
        if parent is None:
            if name in os.listdir(root):
                yield root, name, False
        elif parent in os.listdir(root):
            with _directory(parent, root) as fd:
                if name in os.listdir(fd):
                    yield fd, name, True


@contextmanager
def trial_cache(home):
    """Wrap one synchronous call using a dedicated <trial>/home as CODEX_HOME."""
    home = Path(home)
    if home.name != "home" or home.is_symlink():
        raise ValueError("Expected an isolated <trial>/home directory")
    with _directory(home) as root:
        fcntl.flock(root, fcntl.LOCK_EX | fcntl.LOCK_NB)
        for real in (Path.home(), Path.home() / ".codex", os.getenv("CODEX_HOME")):
            if real and os.path.exists(real) and os.path.samefile(root, real):
                raise ValueError("Cannot use the current user or Codex home")
        # Reject reuse before starting so a misconfigured run cannot erase old data.
        if any(_targets(root)):
            raise FileExistsError("Use a fresh trial home without existing caches")
        try:
            yield
        finally:
            for fd, name, directory in _targets(root):
                _remove(fd, name, directory=directory)


def clean_trial(launch):
    """Adapt launch(directory, ...) without changing its inputs, output or timeout."""
    @wraps(launch)
    def run(directory, *args, **kwargs):
        with trial_cache(Path(directory) / "home"):
            return launch(directory, *args, **kwargs)
    return run
