"""A pretend deployment: copy a file into a folder. Usage: python deploy.py FILE FOLDER"""
import os
import shutil
import sys

source, target = sys.argv[1], sys.argv[2]
os.makedirs(target, exist_ok=True)
shutil.copy(source, target)
print("deployed", os.path.basename(source), "to", target)
