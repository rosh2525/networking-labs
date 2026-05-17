#!/usr/bin/env bash
set -euo pipefail

mn -c >/dev/null 2>&1 || true

for br in s1 s2 s3 spine1 spine2 leaf1 leaf2 r1 r2 r3 r4; do
  ovs-vsctl --if-exists del-br "$br" || true
done

ip netns list | awk '{print $1}' | while read -r ns; do
  case "$ns" in
    h*|r*|leaf*|spine*) ip netns del "$ns" 2>/dev/null || true ;;
  esac
done

echo "cleanup complete"

