# 14 pathlib iterdir

from pathlib import Path
folder = Path("MCA_Projects")
folder.mkdir(exist_ok=True)
for item in folder.iterdir():
    print(item.name)
