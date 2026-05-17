# Lab 02: STP Loop Prevention

## Objective

Verify that STP blocks redundant Layer 2 paths and prevents loops.

## Topology

```text
      s1
     /  \
    /    \
   s2 -- s3
```

Hosts may be attached to s1 and s2 for reachability testing.

## Capture Plan

Capture BPDUs and ping loss during failover.

