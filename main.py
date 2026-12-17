"""JSON Cleanup Sprint: writes /output/entry.txt.

The entry is one Node.js 22 program: read a JSON array from stdin,
keep the first record for each id, sort survivors by ascending
numeric id, write the JSON array to stdout, every field preserved.
"""

import os

ENTRY = """// main.mjs — JSON cleanup: first record per id, numeric sort.
import { readFileSync } from 'node:fs';

// Read all of stdin once; input is always a valid JSON array.
const records = JSON.parse(readFileSync(0, 'utf8'));

// One pass: index by id, but never overwrite, so the first
// record for an id wins and later duplicates are dropped.
// Records themselves are untouched, so every field survives.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Sort survivors by id as numbers, not strings, so negatives
// and large safe integers order correctly. Comparing with <
// and > avoids any subtraction overflow near the safe limit.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id),
);

// Exactly the resulting JSON array, nothing else on stdout.
// An empty input array naturally yields an empty array.
process.stdout.write(JSON.stringify(cleaned));
"""


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError(f"entry length {len(ENTRY)} outside gate 1..1000")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
