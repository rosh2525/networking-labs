# Failure Cases

## FC1: Spine link down

Disable leaf1-spine1.

Expected:

- ECMP reduces to one next hop.
- traffic continues through spine2.

## FC2: Route filter removes one path

Apply filter on one spine.

Expected:

- only one route/path remains.

