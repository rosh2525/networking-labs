# Failure Cases

## FC1: Wrong DSCP marking

Generate traffic with wrong DSCP.

Expected:

- traffic does not enter expected class.

## FC2: Policy not applied

Configure policy but do not attach it to interface.

Expected:

- counters do not increment as expected.

