"""Writes the Node.js JSON cleanup program text (max 1000 chars) to /output/entry.txt."""

import os

PROGRAM = """const fs = require('fs');

// Read the whole JSON array of records from stdin.
const records = JSON.parse(fs.readFileSync(0, 'utf8'));

// One pass: keep only the first record seen for each id.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Numeric sort (negatives and large safe integers order correctly),
// then print exactly the resulting JSON array, every field preserved.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);
process.stdout.write(JSON.stringify(cleaned));
"""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(PROGRAM)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(PROGRAM)


if __name__ == "__main__":
    main()
