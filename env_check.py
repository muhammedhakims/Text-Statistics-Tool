import platform
import sys
from importlib.metadata import PackageNotFoundError, version

print(f"Python: {platform.python_version()}")
for package in ("pytest",):
    try:
        print(f"{package}: {version(package)}")
    except PackageNotFoundError:
        print(f"{package}: not installed")
