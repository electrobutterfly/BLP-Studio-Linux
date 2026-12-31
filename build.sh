#!/usr/bin/env bash
# Linux build: virtual environment, pinned dependencies, tests and the
# one-file executable in build/. That is all source users need; the AppImage
# helper for releases lives in .local/ (gitignored, agent-maintained).
# Usage: ./build.sh [path/to/python3]
set -euo pipefail
cd "$(dirname "$0")"
PYTHON_ARG="${1:-python3}"
if [ ! -x .venv/bin/python ]; then
    "$PYTHON_ARG" -m venv .venv
fi
BUILD_PYTHON=.venv/bin/python
"$BUILD_PYTHON" -m pip install --quiet -r requirements-build.txt
for test in test_blp_studio.py test_formats.py test_desktop.py; do
    "$BUILD_PYTHON" "$test"
done
"$BUILD_PYTHON" -m PyInstaller --noconfirm --clean --distpath build --workpath build/work BLPStudio.spec
"$BUILD_PYTHON" test_release.py build/BLP-Studio-Linux
