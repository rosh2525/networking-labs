# Lab 03: LAG / Port-Channel

## Objective

Verify LAG formation, flow distribution, member failure, and recovery.

## Topology

```text
h1 --- s1 == link1 == s2 --- h2
          == link2 ==
```

## Traffic

Use multiple flows with `iperf3 -P` to test distribution.

