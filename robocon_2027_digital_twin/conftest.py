"""Root pytest configuration: register all ament_python package roots under src/ on sys.path."""

from pathlib import Path
import sys

_WS_ROOT = Path(__file__).resolve().parent
_SRC_DIR = _WS_ROOT / "src"

if _SRC_DIR.is_dir():
    for pkg_dir in sorted(_SRC_DIR.iterdir()):
        if pkg_dir.is_dir() and (pkg_dir / pkg_dir.name).is_dir():
            p = str(pkg_dir)
            if p not in sys.path:
                sys.path.insert(0, p)
