import struct
import sys

DATA_RVA = 0x9000
DATA_LEN = 0x26
KEY_LEN = 4

with open(sys.argv[1], "rb") as f:
    d = f.read()

pe = struct.unpack_from("<I", d, 0x3C)[0]
sections = struct.unpack_from("<H", d, pe + 6)[0]
table = pe + 24 + struct.unpack_from("<H", d, pe + 20)[0]

for i in range(sections):
    vsize, va, rsize, raw = struct.unpack_from(
        "<IIII", d, table + i * 40 + 8
    )

    if va <= DATA_RVA < va + max(vsize, rsize):
        start = raw + DATA_RVA - va

        data = d[start:start + DATA_LEN]
        key = d[start + DATA_LEN:start + DATA_LEN + KEY_LEN]

        decoded = bytes(
            b ^ key[j % KEY_LEN]
            for j, b in enumerate(data)
        )

        print(decoded.decode())
        break
