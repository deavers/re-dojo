"""[Crackme 13] Reference solution (SPOILER): decrypt every letter from the tables in the source.

Shard j: key = (j * 0x1F + 0x6D) & 0xFF; plain = c ^ key; key = rol8(key, 1) ^ c. A letter is the shards of its
kLetters row up to 0xFF. Letter 6 (never decrypted by the program) holds the words; the words are not stored
here - they are read from the decrypted letter.
"""
import pathlib
import re

SOURCE = pathlib.Path(__file__).resolve().parents[1] / "crackme13_archivist_letters.cpp"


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


def all_letters() -> list[str]:
    blob, shards, letters = tables()
    return ["".join(decrypt_shard(blob, shards, j) for j in row if j != 0xFF) for row in letters]


def words() -> str:
    for letter in all_letters():
        m = re.match(r"Sealed letter: the door answers to (.+)\.$", letter)
        if m:
            return m.group(1)
    raise AssertionError("sealed letter not found")


def answer() -> str:
    return words() + "\n"


def _from_letter(prefix: str) -> str:
    for letter in all_letters():
        if letter.startswith(prefix):
            return letter
    raise AssertionError(prefix)


WRONG = [
    # The rumour the program prints at start (decrypted at run time - what a memory dump shows).
    re.search(r"answers to (.+)\.$", _from_letter("Rumour")).group(1) + "\n",
    # The draft letter (in the tables too, but not the sealed one).
    re.search(r"answers to (.+)\.$", _from_letter("Draft")).group(1) + "\n",
    # The sealed letter's words with the full stop, in capitals, without dashes; the whole letter.
    words() + ".\n",
    words().upper() + "\n",
    words().replace("-", "") + "\n",
    _from_letter("Sealed") + "\n",
    # Format (exit 2): empty line, longer than 64 characters, a control character.
    "\n",
    "x" * 65 + "\n",
    "door\tkey\n",
]
