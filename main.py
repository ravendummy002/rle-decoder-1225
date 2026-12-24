import os, sys
from operator import mul

try:
    names = os.listdir("/input")
except OSError:
    names = ()

if names:
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    out = open("/output/" + name[:-3] + ".out", "wb")
else:
    data = sys.stdin.buffer.read()
    out = sys.stdout.buffer

translate = data.translate
letters = translate(None, b"0123456789\n\r").decode()
counts = map(int, translate(bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)).split())
out.write("".join(map(mul, letters, counts)).encode() + b"\n")
out.close()
