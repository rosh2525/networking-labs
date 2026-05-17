# Expected Behavior

| Source | Destination | Expected |
| --- | --- | --- |
| h1 | h3 | PASS |
| h2 | h4 | PASS |
| h1 | h2 | FAIL |
| h1 | h4 | FAIL |
| h2 | h3 | FAIL |

## Evidence

- Same-VLAN ping succeeds.
- Cross-VLAN ping fails without routing.
- MAC/FDB entries are learned under the correct VLAN.
- ARP broadcasts remain inside the VLAN.

## Scripted Pass Criteria

`commands.sh` passes only if:

- h1 -> h3 succeeds.
- h2 -> h4 succeeds.
- h1 -> h2 fails.
- h1 -> h4 fails.
- h2 -> h3 fails.
- Removing VLAN 10 from the trunk breaks h1 -> h3.
- VLAN 20 still works after VLAN 10 is removed from the trunk.
