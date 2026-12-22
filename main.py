import os


def encode(data):
    n = len(data)
    if n == 0:
        return b""
    if n == 1:
        return data + b"1"
    whole = int.from_bytes(data, "little")
    ones = int.from_bytes(b"\x01" * n, "little")
    low7 = ones * 127
    diff = whole ^ (whole >> 8)
    # e has a 1 byte wherever a letter equals the next letter.
    e = ones ^ (((((diff & low7) + low7) | diff) >> 7) & ones)
    # h has a 1 byte at every run start (plus one spare byte past the end).
    h = ((ones ^ e) << 8) | 1
    head = data[:64]
    changes = sum(head[i] != head[i - 1] for i in range(1, len(head)))
    if changes <= 4 and h.bit_count() < 4001:
        marks = h.to_bytes(n + 1, "little")[:n]
        pieces = []
        pos = 0
        while pos != -1:
            nxt = marks.find(1, pos + 1)
            end = n if nxt == -1 else nxt
            pieces.append(data[pos:pos + 1] + str(end - pos).encode())
            pos = nxt
        return b"".join(pieces)
    spread = h * 255
    letters = (whole & spread).to_bytes(n, "little")
    if not e:
        out = bytearray(2 * n)
        out[0::2] = data
        out[1::2] = b"1" * n
        return bytes(out)
    # tK has a 1 byte wherever at least K more equal letters follow.
    t1 = e
    t2 = t1 & (t1 >> 8)
    t3 = t2 & (t1 >> 16)
    t4 = t2 & (t2 >> 16)
    t5 = t4 & (t1 >> 32)
    t6 = t4 & (t2 >> 32)
    t7 = t4 & (t3 >> 32)
    t8 = t4 & (t4 >> 32)
    t9 = t8 & (t1 >> 64)
    t10 = t9 & (t1 >> 72)
    capped = t1 + t2 + t3 + t4 + t5 + t6 + t7 + t8 + t9 + t10
    digits = (((ones * 49) + capped) & spread).to_bytes(n, "little")
    out = bytearray(2 * n)
    out[0::2] = letters
    out[1::2] = digits
    result = out.translate(None, delete=b"\x00")
    if t9:
        result = result.replace(b":", b"10")
    if t10:
        long_marks = (t10 & h).to_bytes(n, "little")
        marks = h.to_bytes(n + 1, "little")[:n]
        lengths = []
        pos = long_marks.find(1)
        while pos != -1:
            nxt = marks.find(1, pos + 1)
            lengths.append((n if nxt == -1 else nxt) - pos)
            pos = long_marks.find(1, pos + 1)
        parts = bytes(result).split(b";")
        result = parts[0] + b"".join(
            str(length).encode() + part
            for length, part in zip(lengths, parts[1:])
        )
    return bytes(result)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as handle:
        data = handle.read().strip(b"\r\n")
    os.makedirs(out_dir, exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "wb") as handle:
        handle.write(encode(data))


if __name__ == "__main__":
    main()
