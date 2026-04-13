import hashlib
import os

_WORDLIST_PATH = os.path.join(os.path.dirname(__file__), "orchard_street_diceware.txt")
_WORDLIST = []

with open(_WORDLIST_PATH, "r") as f:
    for line in f:
        line = line.strip()
        if line and not line.startswith("#"):
            parts = line.split("\t")
            if len(parts) == 2:
                _WORDLIST.append(parts[1])

assert len(_WORDLIST) == 7776, f"EFF wordlist should have 7776 words, got {len(_WORDLIST)}"

WORDLIST_SIZE = len(_WORDLIST)


def generate_passphrase_from_dice(roll_data: str, num_words: int = 6) -> list[str]:
    entropy_bytes = hashlib.sha256(roll_data.encode()).digest()
    n = int.from_bytes(entropy_bytes, "big")

    words = []
    for _ in range(num_words):
        n, idx = divmod(n, WORDLIST_SIZE)
        words.append(_WORDLIST[idx])

    return words


def generate_passphrase_from_bytes(entropy_bytes: bytes, num_words: int = 6) -> list[str]:
    n = int.from_bytes(entropy_bytes, "big")

    words = []
    for _ in range(num_words):
        n, idx = divmod(n, WORDLIST_SIZE)
        words.append(_WORDLIST[idx])

    return words
