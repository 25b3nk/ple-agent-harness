#!/usr/bin/env bash
# Tier 0: unit tests with a fake session + scripted model. No Docker, network or keys.
set -euo pipefail
cd "$(dirname "$0")/.."
exec uv run -q --no-project --python 3.12 \
  --with-requirements requirements.txt --with pytest==8.4.2 \
  python -m pytest -q -p no:cacheprovider tests "$@"
