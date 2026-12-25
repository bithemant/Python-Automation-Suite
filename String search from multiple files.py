import os
text = input("input text : ")
path = input("path : ")


def getfiles(path):
    for root, _dirs, files in os.walk(path):
        for file_name in files:
            file_path = os.path.join(root, file_name)
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    found = text in f.read()
            except (UnicodeDecodeError, OSError):
                # Skip binary or unreadable files instead of crashing.
                continue
            if found:
                print(text + " found in ")
                print(os.path.abspath(file_path))
                return True
    print(text + " not found! ")
    return False


getfiles(path)
