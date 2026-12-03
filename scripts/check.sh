#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
python3 cms/tests/test_payload_wrap.py -q
python3 -m unittest discover -s tests -q
