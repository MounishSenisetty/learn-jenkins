"""Zip the app into dist/wordstats-<version>.zip."""
import os
import zipfile

import wordstats

os.makedirs("dist", exist_ok=True)
path = os.path.join("dist", "wordstats-%s.zip" % wordstats.VERSION)
with zipfile.ZipFile(path, "w") as z:
    z.write("wordstats.py")
print("built", path)
