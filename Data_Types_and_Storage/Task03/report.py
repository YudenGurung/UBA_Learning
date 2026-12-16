from Query1 import report as r1
from Query2 import report as r2
from Query3 import report as r3
report = r1+r2+r3
with open(".\\Task03\\summary.txt", "w") as f:
        f.write(report)
