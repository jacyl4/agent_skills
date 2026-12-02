import unittest
from pathlib import Path


def symlink_or_skip(link: Path, target: Path, *, directory: bool = False) -> None:
    """Create a real symlink when the test account has Windows symlink privileges."""
    try:
        link.symlink_to(target, target_is_directory=directory)
    except OSError as exc:
        if getattr(exc, "winerror", None) != 1314:
            raise
        raise unittest.SkipTest("Windows account lacks permission to create symbolic links") from exc
