# Failure Cases

## FC1: Wrong direction

Apply rule on wrong interface/direction.

Expected:

- traffic does not match intended rule.

## FC2: Wrong priority

Broad permit rule shadows deny rule.

Expected:

- denied traffic unexpectedly passes.

