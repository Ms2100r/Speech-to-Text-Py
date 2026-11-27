from gtts import gTTS 
import random
import sys
import glob
import os
import shutil

sys.stderr = open(os.devnull, "w")

num = random.randint(1, 999)

texts = sys.argv[1]
text = f"{texts}"
tts = gTTS(text=text, lang='en')
files = f"{texts}.wav"

tts.save(f"{files}")

src_pattern = os.path.expanduser("./*.wav")
dst_dir = os.path.expanduser("~/Downloads")
os.makedirs(dst_dir, exist_ok=True)
for file_path in glob.glob(src_pattern):
    shutil.move(file_path, dst_dir)
