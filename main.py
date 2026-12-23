import os

LETTER_TO_SPACE = bytes.maketrans(
    b"abcdefghijklmnopqrstuvwxyz", b" " * 26
)


def decode(data):
    if len(data) < 400:
        out = bytearray()
        i = 0
        n = len(data)
        while i < n:
            letter = data[i]
            i += 1
            count = data[i] - 48
            i += 1
            while i < n and 48 <= data[i] <= 57:
                count = count * 10 + data[i] - 48
                i += 1
            out.extend(bytes([letter]) * count)
        return bytes(out)
    letters = data.translate(None, b"0123456789")
    tokens = data.translate(LETTER_TO_SPACE).split()
    small = {str(c).encode(): c for c in range(1, 64)}
    runs = [None] * 256
    for offset in range(26):
        letter = 97 + offset
        runs[letter] = [bytes([letter]) * c for c in range(64)]
    get = small.get
    return b"".join(
        [
            runs[letter][count]
            if (count := get(token)) is not None
            else runs[letter][1] * int(token)
            for letter, token in zip(letters, tokens)
        ]
    )


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [entry for entry in os.listdir(in_dir) if entry.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as handle:
        data = handle.read()
    if data.endswith(b"\n"):
        data = data[:-1]
    answer = decode(data) + b"\n"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as handle:
        handle.write(answer)


main()
