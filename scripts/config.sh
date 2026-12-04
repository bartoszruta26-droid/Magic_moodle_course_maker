#!/usr/bin/env bash
# Source this file for local defaults; credentials are supplied separately.
# It never logs, fetches or assigns a token, or contacts a Moodle server.
if [[ "${BASH_SOURCE[0]}" == "$0" ]]; then
  printf '%s\n' 'Source scripts/config.sh; provide MOODLE_URL and MOODLE_TOKEN through your private environment.' >&2
  exit 2
fi
MAGIC_MOODLE_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export MAGIC_MOODLE_ROOT
export PYTHONPATH="$MAGIC_MOODLE_ROOT${PYTHONPATH:+:$PYTHONPATH}"
export MOODLE_VERIFY_TLS="${MOODLE_VERIFY_TLS:-true}"
export MOODLE_TIMEOUT="${MOODLE_TIMEOUT:-30}"
