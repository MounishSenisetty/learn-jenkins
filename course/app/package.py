"""Zip the app into dist/calc-<version>.zip (a "build artifact")."""
import os
import zipfile

import calc

os.makedirs("dist", exist_ok=True)
path = os.path.join("dist", "calc-%s.zip" % calc.VERSION)
with zipfile.ZipFile(path, "w") as z:
    z.write("calc.py")
print("built", path)
