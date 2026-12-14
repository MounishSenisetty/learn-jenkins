"""A pretend deployment: copy the zip into a folder. Usage: python deploy.py ZIP TARGET_FOLDER"""
import os
import shutil
import sys

zip_path, target = sys.argv[1], sys.argv[2]
os.makedirs(target, exist_ok=True)
shutil.copy(zip_path, target)
print("deployed", os.path.basename(zip_path), "to", target)
