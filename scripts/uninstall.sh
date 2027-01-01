#!/usr/bin/env bash
set -eu
exec python3 -B "$(dirname "${BASH_SOURCE[0]}")/links.py" uninstall "$@"
