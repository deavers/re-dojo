"""[Crackme 13] Reference solution (SPOILER): decrypt every shard from the tables in the source.

Shard j: key = (j * 0x1F + 0x6D) & 0xFF; plain = c ^ key; key = rol8(key, 1) ^ c. A letter with a row is the shards
of its kLetters row up to 0xFF. The sealed letter has no row: its shards are a run of consecutive shard numbers that
no row uses, in reading order (junk shards that no row uses are scattered, mostly alone). The words are not stored
here - they are read from the decrypted shards.
"""
import pathlib
import re

SOURCE = pathlib.Path(__file__).resolve().parents[1] / "crackme13_archivist_letters.cpp"
SEALED_RX = re.compile(r"Sealed letter: the door answers to ([^.]+)\.")


def _array(text: str, name: str) -> str:
    m = re.search(name + r"\[\]\s*(?:\[\w+\])?\s*=\s*\{(.*?)\n\};", text, re.S)
    assert m, name
    return m.group(1)


def tables():
    text = SOURCE.read_text(encoding="utf-8")
    blob = [int(x, 16) for x in re.findall(r"0x([0-9A-F]{2})", _array(text, "kBlob"))]
    shards = [(int(o), int(n)) for o, n in re.findall(r"\{(\d+), (\d+)\}", _array(text, "kShards"))]
    letters = [[int(x) for x in row.split(",")] for row in re.findall(r"\{([\d, ]+)\}", _array(text, "kLetters"))]
    return blob, shards, letters


def rol8(v: int, n: int) -> int:
    return ((v << n) | (v >> (8 - n))) & 0xFF


def decrypt_shard(blob, shards, j: int) -> str:
    key = (j * 0x1F + 0x6D) & 0xFF
    offset, length = shards[j]
    out = []
    for c in blob[offset:offset + length]:
        out.append(chr(c ^ key))
        key = rol8(key, 1) ^ c
    return "".join(out)


def row_letters() -> list[str]:
    """Every letter the program can assemble (also what patching the letter number of a call reaches)."""
    blob, shards, letters = tables()
    return ["".join(decrypt_shard(blob, shards, j) for j in row if j != 0xFF) for row in letters]


def unused_runs() -> list[list[int]]:
    """Runs of consecutive shard numbers that no row uses."""
    blob, shards, letters = tables()
    used = {j for row in letters for j in row}
    runs, cur = [], []
    for j in range(len(shards)):
        if j in used:
            if cur:
                runs.append(cur)
            cur = []
        else:
            cur.append(j)
    if cur:
        runs.append(cur)
    return runs


def glue(run) -> str:
    blob, shards, _ = tables()
    return "".join(decrypt_shard(blob, shards, j) for j in run)


def sealed_run() -> list[int]:
    return max(unused_runs(), key=len)


def words() -> str:
    m = SEALED_RX.search(glue(sealed_run()))
    assert m, "sealed letter not found"
    return m.group(1)


def answer() -> str:
    return words() + "\n"


def _from_row(prefix: str) -> str:
    return next(letter for letter in row_letters() if letter.startswith(prefix))


def _misordered() -> str:
    """The sealed run glued with two middle shards swapped: the words come out scrambled."""
    run = sealed_run()
    k = len(run) - 3
    run = run[:k] + [run[k + 1], run[k]] + run[k + 2:]
    text = glue(run)
    tail = text.split("answers to ", 1)[1]
    return tail.split(".", 1)[0]


WRONG = [
    # The rumour the program prints at start (decrypted at run time - what a memory dump shows).
    re.search(r"answers to (.+)\.$", _from_row("Rumour")).group(1) + "\n",
    # Every row the program can assemble - what patching the letter number of a call (mov esi, 2 -> 5 / 6) shows:
    # the draft letter's words; the ledger has none.
    re.search(r"answers to (.+)\.$", _from_row("Draft")).group(1) + "\n",
    # The sealed shards put in the wrong order.
    _misordered() + "\n",
    # The sealed letter's words with the full stop, in capitals, without dashes; the whole letter.
    words() + ".\n",
    words().upper() + "\n",
    words().replace("-", "") + "\n",
    SEALED_RX.search(glue(sealed_run())).group(0) + "\n",
    # Format (exit 2): empty line, longer than 64 characters, a control character.
    "\n",
    "x" * 65 + "\n",
    "door\tkey\n",
]
assert _misordered() != words()
assert not any(words() in letter for letter in row_letters())
