# JSON Cleanup Sprint: One Program, Perfect Output

Entry for the make.fun bounty
`u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88`.

`main.py` writes `/output/entry.txt`: one Node.js 22 program (standard
library only) that reads a JSON array of objects from stdin, keeps the
first record for each `id`, sorts survivors by ascending numeric `id`
(negatives and large safe integers handled numerically), and writes the
resulting JSON array to stdout with every field preserved. Empty arrays
return an empty array.

One pass with a `Map` (first record wins, never overwritten), then one
numeric sort — no quadratic work.
