import os
import sys

for root, dirs, files in os.walk('.', topdown=True):
    if root.startswith('./.git'):
        continue
    for name in files:
        fullname = os.path.join(root, name)[2:]
        newname = fullname.replace('/', '_')
        print(fullname, newname)
        os.rename(fullname, newname)
