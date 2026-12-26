# Two Drops Left: The Passive-Aggressive Coffee Machine Note

A one-line entry for the make.fun competition of the same name: the polite
note taped to a shared coffee machine after someone left two drops in the pot.

## Run

```sh
python3 main.py
```

Writes the entry line to `$OUTPUT_DIR/entry.txt` when `OUTPUT_DIR` is set,
otherwise to `/output/entry.txt`. The line is validated against the
competition's 180-character gate before writing.
