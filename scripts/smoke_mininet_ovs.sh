#!/usr/bin/env bash
set -euo pipefail

mn -c >/dev/null 2>&1 || true
mn --test pingall --topo single,2 --switch ovs,failMode=standalone --controller none

