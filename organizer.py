import os
import shutil

os.mkdir("ტექსტები")
os.mkdir("სურათები")
os.mkdir("მუსიკა")

ფაილები = os.listdir()

for ფაილი in ფაილები:
    if ფაილი.endswith(".txt"):
        shutil.move(ფაილი, "ტექსტები")
    elif ფაილი.endswith(".jpg"):
        shutil.move(ფაილი, "სურათები")
    elif ფაილი.endswith(".mp3"):
        shutil.move(ფაილი, "მუსიკა")
