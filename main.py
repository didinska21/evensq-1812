import os

name = os.listdir("/input")[0]
data = open("/input/" + name, "rb").read()
# Parity from the last digit avoids converting huge odd integers;
# even values (up to 1,000 digits) are squared exactly with Python int.
total = sum(int(x) ** 2 for x in data.split() if x[-1] in b"02468")
fd = os.open("/output/" + name[:-2] + "out", os.O_WRONLY | os.O_CREAT | os.O_TRUNC)
os.write(fd, str(total).encode() + b"\n")
os._exit(0)
