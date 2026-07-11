import os 
from pathlib import Path
from datetime import datetime

def removeFolderContent(directory):
    dirs, files = getDirItems(directory)
    if dirs:
        for dir in dirs:
            removeFolderContent(dir)
            dir.rmdir()
    if files:
        for file in files:
            file.unlink()
    
def getDirItems(path):
    dirFiles = []
    dirDirectories = []
    for child in path.iterdir():
        if child.is_file():
            dirFiles.append(child)
        elif child.is_dir():
            dirDirectories.append(child)
    return dirDirectories, dirFiles

def createDir(dir_key):
    key_work_path = copy_to_path / dir_key
    return key_work_path

def copyItem(path, dir_key):
    path.copy_into(copy_to_path / dir_key)

def recursiveCopyFunc(directory):
    dirs, files = getDirItems(directory)
    if files:
        for file in files:
            if file.suffix not in known_dirs:
                known_dirs.append(file.suffix)
                Path.mkdir(copy_to_path / file.suffix)
            copyItem(file, copy_to_path / file.suffix)
    if dirs:
        for dir in dirs:
            recursiveCopyFunc(dir)
    

copy_from_path = Path.home() / "Desktop"
copy_to_path = Path.cwd() / "organizedFolder"
copy_to_BK_path = Path.cwd() / "BK_organizedFolder"

known_dirs = []

if Path.exists(copy_to_path):
    copy_to_BK_path.mkdir(parents=True, exist_ok=True)
    time = datetime.now().strftime('%Y%m%d_%H%M%S')
    tmp_pather = copy_to_BK_path / f"OLD_{time}"
    Path.copy(copy_to_path, tmp_pather)
    removeFolderContent(copy_to_path)

copy_to_path.mkdir(parents=True, exist_ok=True)

recursiveCopyFunc(copy_from_path)