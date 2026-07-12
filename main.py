import os
from pathlib import Path
import shutil
from datetime import datetime
from organizer.Organizer import Organizer


def main():
    pass

def organize_with_date(source, destination, copy=True , date_type="created" ):
    
    source_path = Path(source)
    destination_path = Path(destination)
    
    copied = 0
    moved = 0
    failed = 0
    
    for file in source_path.rglob("*"):
        
        if  file.is_file():  
            stat = file.stat()

            if date_type == "modified":
                timestamp = stat.st_mtime
            elif date_type == "accessed":
                timestamp = stat.st_atime
            else:
                timestamp = getattr(stat, "st_birthtime", stat.st_mtime)
            date = datetime.fromtimestamp(timestamp)
            
            filename = date.strftime("%d-%m-%y")
            
            target_folder = destination_path / filename
            target_folder.mkdir(parents=True, exist_ok=True)
            
            target_file = target_folder / file.name

            counter = 1
            while target_file.exists():
                target_file = target_folder / f"{file.stem}_{counter}{file.suffix}"
                counter+=1
            
            try:
                if copy:
                    shutil.copy2(file, target_file)
                    copied+=1
                    print(f"Copied {file} -> {target_file}")
                else:
                    shutil.move(file, target_file)
                    moved+=1
                    print(f"Moved {file} -> {target_file}")
            except Exception as e:
                failed+=1
                print(f"Failed to process {file}: {e}")

    return {
        "Copied" : copied,
        "Moved" : moved,
        "Failed" : failed
    }      



if __name__ == "__main__":
    obj = Organizer()
    obj.organize_with_type(r"C:\\Users\rites\\OneDrive\Desktop\Test\t1",r"C:\\Users\rites\\OneDrive\Desktop\Test" , copy=True)
    
    
    
