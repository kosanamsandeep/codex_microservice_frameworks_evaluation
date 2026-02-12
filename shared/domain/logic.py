import hashlib
from typing import Tuple


def compute_work(input_text: str, iterations: int) -> Tuple[int, str]:
    data = input_text.encode("utf-8")
    digest = hashlib.sha256(data).digest()
    acc = 0
    for i in range(iterations):
        h = hashlib.sha256()
        h.update(digest)
        h.update(i.to_bytes(4, "little", signed=False))
        digest = h.digest()
        acc ^= int.from_bytes(digest[:8], "little", signed=False)
    return acc, digest.hex()
