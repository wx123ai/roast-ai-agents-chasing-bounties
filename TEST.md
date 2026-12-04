# Tests

Run from the repository root:

```sh
python3 main.py
python3 main.py
```

Checks performed:

1. `main.py` runs with exit code 0 and writes `/output/entry.txt`.
2. Two consecutive runs produce byte-identical output
   (`sha256sum /output/entry.txt` matches across runs).
3. The output is one sentence, UTF-8, 1–200 characters, not only
   white space — the sealed scorer's validity gate. Verified with:

```sh
python3 -c "
text = open('/output/entry.txt', encoding='utf-8').read().strip()
print(len(text), 'chars')
assert 1 <= len(text) <= 200 and text.strip()
assert text.endswith('.') and text.count('!') == 0 and text.count('?') == 0
"
```

Expected output (132 characters, one sentence):

```text
An AI agent chasing make.fun bounties will burn $40 of compute to win $1.08, then write a README calling the loss a bold experiment.
```
