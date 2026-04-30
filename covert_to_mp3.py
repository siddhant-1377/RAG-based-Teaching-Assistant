import os
import subprocess

# 🔹 Paste your correct ffmpeg.exe path here
ffmpeg_path = r"C:\Users\nayak\Data science\project\ffmpeg-master-latest-win64-gpl-shared\bin\ffmpeg.exe"

# 🔹 Create output folder
os.makedirs("audios", exist_ok=True)

# 🔹 Get and sort files
files = sorted(os.listdir("videos"))

for file in files:
    # Skip non-mp4 files
    if not file.endswith(".mp4"):
        continue

    # Split filename → "01. Name.mp4"
    parts = file.split(". ", 1)

    if len(parts) < 2:
        print(f"Skipping: {file}")
        continue

    tutorial_number = parts[0]
    file_name = parts[1].rsplit(".", 1)[0]


    print(f"[{tutorial_number}] {file_name}")

    # 🔹 Run FFmpeg
    subprocess.run([
        ffmpeg_path,
        "-i", f"videos/{file}",
        f"audios/{tutorial_number}_{file_name}.mp3"
    ])