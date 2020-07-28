import os
import sys

for root, dirs, files in os.walk('.', topdown=True):
    for name in files:
        if '.rst' in name:
            fullname = os.path.join(root, name)
            new_name = fullname[:-4] + '.md'
            print(fullname, new_name)
            os.system(f"pandoc {fullname} -f rst -t markdown -o {new_name} && rm {fullname}")
