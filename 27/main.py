import os
def arrange_files(files,ext):
    files_with_extension=[f for f in files if f.endswith(ext)]
    return files_with_extension
    for i,file in enumerate(files_with_extension):
        os.rename(file,f"photo-{i+1}{ext}")
    return files_with_extension
if __name__=="__main__":
    files=os.listdir(".")
    print(arrange_files(files,".jpg"))