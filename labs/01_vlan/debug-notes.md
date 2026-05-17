# Debug Notes

Use this checklist:

1. Are host IPs correct?
2. Are access ports assigned to the intended VLAN?
3. Does the trunk allow the VLAN?
4. Does `ovs-appctl fdb/show <bridge>` show MACs in expected places?
5. Does tcpdump show ARP crossing the trunk for the correct VLAN?

Root cause format:

```text
Symptom:
Evidence:
Root cause:
Fix:
Verification after fix:
```

## Completed Run Notes

When `commands.sh` runs successfully, check:

- `artifacts/reachability_matrix.csv`
- `artifacts/ping_outputs.txt`
- `artifacts/ovs_vswitchd_config.txt`
- `artifacts/fdb_s1_before_failure.txt`
- `artifacts/fdb_s2_before_failure.txt`
- `artifacts/failure_vlan10_removed_from_trunk.txt`
- `captures/h2_vlan20_during_h1_arp.pcap`

The key debugging lesson:

```text
If h1 and h3 are in the same IP subnet but cannot ping, do not jump to routing.
Check VLAN membership and trunk allowed VLANs first.
```
