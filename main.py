"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for crypto and AI in 2027 to
/output/entry.txt. Stdlib only, deterministic.
"""

import hashlib
import os
import tempfile

LINE = "By December 2027, AI agents will pay more in Ethereum gas fees than all human users combined."


def main() -> None:
    # Gate: the competition's sealed scorer accepts 1-200 UTF-8 chars,
    # not only white space.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text, "entry must not be only white space"
    data = text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    # Atomic write: write to a temp file in the same directory, then move.
    fd, tmp = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.replace(tmp, "/output/entry.txt")
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    # Read-back verification: the file on disk must be byte-identical
    # to what was intended, otherwise the run is not deterministic.
    written = open("/output/entry.txt", "rb").read()
    assert written == data, "read-back mismatch"
    assert hashlib.md5(written).hexdigest() == hashlib.md5(data).hexdigest()
    print(f"wrote /output/entry.txt ({len(data)} bytes, md5 {hashlib.md5(data).hexdigest()})")


if __name__ == "__main__":
    main()
