# Expected Behavior

- OSPF neighbors reach Full state.
- All router loopbacks are reachable.
- OSPF routes appear in routing table.
- Link failure triggers reconvergence through alternate path.

## Evidence

- `show ip ospf neighbor`
- `show ip route ospf`
- timestamped ping loss during failure
- OSPF hello packet capture

