import os

files= {
    "downloads": os.path.join(os.path.expanduser("~"), "Downloads"),
    "documents": os.path.join(os.path.expanduser("~"), "Documents"),
    "desktop": os.path.join(os.path.expanduser("~"), "Desktop")
}

def open_file(file):
    name = file.lower().strip()

    if name in files:
        path = files[name]

        if os.path.exists(path):
            os.startfile(path)
            return "Opened"

        return "Folder does not exist"

    return "File or folder not found"
def find_file(filename):

    filename = filename.lower().strip()

    for root, dirs, filenames in os.walk(os.path.expanduser("~")):

        for file in filenames:

            if file.lower() == filename:
                link=os.path.join(root, file)
                os.startfile(link)
                return link
                

    return "File not found"