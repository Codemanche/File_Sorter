import os

import shutil

FILE_CATEGORIES = {
"Images": [".jpg"],
"Videos" :[".mp4"],
"Audio":["mp3"],
"Arvhives" :["zip"],
"Data":[],
"Others":[],
    }

def sort_files(directory):
    """sort the files in appropaite directory"""

    if not os.path.isdir(directory):
        print(f"Error: {directory} is not a valid directory")
        return  
    
    # new folders for each categories 
    for category in FILE_CATEGORIES:
        folder_path = os.path.join(directory,category)
        os.makedirs(folder_path,exist_ok=True)

        # Send file to right folder
        for filename in os.listdir(directory):
            file_path = os.path.join(directory,filename)

            #exclude directories 
            if os.path.isdir(file_path):
                continue

            # read and move based on extension
            file_moved = False
            for category,extensions in FILE_CATEGORIES.items():
                if any (filename.lower().endswith.ext()for ext in extensions):
                    shutil.move(file_path, os.path.join(directory,category,filename))
                    file_moved = True
                    break
                if not file_moved:
                    shutil.move(file_path,os.path.join(directory),"Others",filename)

                    print(f"Files in'{directory}'sorted,Great succes!")

                    directory_to_sort = input("Please enter dir/path:")

                    sort_files(directory_to_sort)