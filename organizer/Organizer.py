from pathlib import Path
import shutil
from datetime import datetime
class Organizer:
    
   
        
    def organize_with_type(self,source, destination, copy=True):

        destination_path = Path(destination)

        source_path = Path(source)

        file_types = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
        "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
        "Videos": [".mp4", ".mkv", ".avi", ".mov"],
        "Audio": [".mp3", ".wav", ".flac", ".aac"],
        "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
        "Python": [".py", ".pyw","ipynb"],
        "JavaScript": [".js", ".jsx", ".ts", ".tsx"],
        "Java": [".java", ".jar"],
        "C_Cpp": [".c", ".cpp", ".h", ".hpp"],
        "CSharp": [".cs"],
        "Web": [".html", ".htm", ".css"],
        "SQL": [".sql"],
        "Shell": [".sh", ".bash"],
        "PowerShell": [".ps1"],
        "Data": [".json", ".xml", ".csv", ".yaml", ".yml"],
        "Others": []
    }
        for file in source_path.rglob("*"):

            if file.is_file():
                
                extension = file.suffix.lower()

                category = "Others"
                
                for foldername, extensions in file_types.items():
                    if extension in extensions:
                        category = foldername
                        break
                target_folder = destination_path / category
                target_folder.mkdir(parents = True, exist_ok=True)
                
                target_file = target_folder / file.name
                
                counter = 1
                
                while target_file.exists():
                    target_file = target_folder / f"{file.stem}_{counter}{file.suffix}"

                    counter+=1
                    
                    
                if copy:
                    shutil.copy2(str(file), str(target_file))
                    print(f"Copied {file} -> {target_folder}")
                else:
                    shutil.move(str(file), str(target_file))

        
    def organize_with_date(self,source, destination, copy=True , date_type="created" ):
        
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




