import os
import shutil

path = input("Introduceți calea folderului: ")

image_extensions = [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".tif", ".webp", ".svg", ".heif", ".heic", ".raw", ".cr2", ".nef", ".orf", ".sr2", ".arw"]
audio_extensions = [".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a",".wma", ".aiff", ".alac", ".amr"]
text_extensions = [".txt", ".md", ".rtf", ".json", ".xml", ".csv", ".yaml", ".yml"]
document_extensions = [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".odt", ".ods", ".odp"]
executable_extensions = [".exe", ".msi", ".bat", ".cmd", ".sh", ".bin", ".apk", ".appimage"]
img = 0
audio = 0
text = 0
document = 0
executable = 0
altele = 0

for item in os.listdir(path):
    item_path = os.path.join(path, item)

    if not os.path.isfile(item_path):
        continue

    index = item.rfind('.')
    if index == -1:
        ext = ""
    else:
        ext = item[index:].lower()

    if ext in image_extensions:
        if img == 0:
            os.makedirs(os.path.join(path, 'Imagini'))
            img = 1
        shutil.move(item_path, os.path.join(path, 'Imagini'))

    elif ext in audio_extensions:
        if audio == 0:
            os.makedirs(os.path.join(path, 'Audio'))
            audio = 1
        shutil.move(item_path, os.path.join(path, 'Audio'))

    elif ext in text_extensions:
        if text == 0:
            os.makedirs(os.path.join(path, 'Fisiere text'))
            text = 1
        shutil.move(item_path, os.path.join(path, 'Fisiere text'))

    elif ext in document_extensions:
        if document == 0:
            os.makedirs(os.path.join(path, 'Documente'))
            document = 1
        shutil.move(item_path, os.path.join(path, 'Documente'))

    elif ext in executable_extensions:
        if executable == 0:
            os.makedirs(os.path.join(path, 'Executabile'))
            executable = 1
        shutil.move(item_path, os.path.join(path, 'Executabile'))

    else:
        if altele == 0:
            os.makedirs(os.path.join(path, 'Altele'))
            altele = 1
        shutil.move(item_path, os.path.join(path, 'Altele'))

print("Totul a fost aranjat")