#!/usr/bin/env bash
# Launch the packaged BLP-Studio-Linux executable next to this script
# or in build/, passing through all arguments.
dir="$(cd "$(dirname "$0")" && pwd)"
if [ -x "$dir/BLP-Studio-Linux" ]; then
    exec "$dir/BLP-Studio-Linux" "$@"
elif [ -x "$dir/build/BLP-Studio-Linux" ]; then
    exec "$dir/build/BLP-Studio-Linux" "$@"
fi
echo "BLP-Studio-Linux not found. Run ./build.sh first." >&2
exit 1
