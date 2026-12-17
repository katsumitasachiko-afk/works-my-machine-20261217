import os
from pathlib import Path


ENTRY = (
    "I wrote “works on my machine” and stopped, because the next line would have exposed "
    "that my only green test was a 7-second run on my actual laptop, with production "
    "data still quietly open in another live browser tab."
)
MIN_ENTRY_CHARS = 210
MAX_ENTRY_CHARS = 274


def build_entry() -> bytes:
    """Build one validated UTF-8 line with platform-independent bytes."""
    payload = f"{ENTRY}\n".encode("utf-8")
    char_count = len(payload.decode("utf-8"))
    if not MIN_ENTRY_CHARS <= char_count <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry has {char_count} characters; expected 210-274")
    if payload.count(b"\n") != 1 or b"\r" in payload:
        raise ValueError("entry must contain exactly one LF-terminated line")
    return payload


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(build_entry())


if __name__ == "__main__":
    main()
