# Expected Behavior

- STP elects a root bridge.
- One redundant port blocks to prevent a loop.
- Traffic forwards over the active tree.
- When an active link fails, STP reconverges and traffic resumes.

## Evidence

- `ovs-appctl stp/show s1`
- `ovs-appctl stp/show s2`
- `ovs-appctl stp/show s3`
- ping loss during link failure
- BPDU packet capture if available

