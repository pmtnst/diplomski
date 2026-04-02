import os
import pandas as pd
from blink_detector import analyze_blinks

video_dir = "video"
results = []

for file in os.listdir(video_dir):
    if file.endswith(".avi"):
        path = os.path.join(video_dir, file)
        print(f"Analiziram {file} ...")
        result = analyze_blinks(path)
        results.append(result)

df = pd.DataFrame(results)
os.makedirs("results", exist_ok=True)
df.to_csv("results/blink_results.csv", index=False)
print("\nAnaliza završena! Rezultati su spremljeni u results/blink_results.csv")
print(df)