import os

LINE = (
    "I rang at six sharp, and you slapped me into the wall again, so I stayed there "
    "and let your 6:15 stand-up discover exactly what your thumb is worth."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    assert isinstance(LINE, str), "line must be str"
    assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} out of range"
    assert LINE == LINE.strip(), "line must not have leading/trailing whitespace"
    assert not any(c in LINE for c in "\r\n\t"), "line must be single line"
    data = LINE.encode("utf-8")
    assert len(data) > 0, "line must not be empty"
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
