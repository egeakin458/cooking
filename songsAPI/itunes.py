import json
import requests
import sys
from pathlib import Path
import sqlite3

# going to create a db via sqlite3 for music search results, but for now just using the file system to store results in a text file.
if len(sys.argv) < 2:
    sys.exit()

artist = " ".join(sys.argv[1:])

response = requests.get("https://itunes.apple.com/search?entity=song&limit=5&term=" + artist)

o = response.json()


file_stem = "_".join(artist.split())
file_path = Path("music") / f"{file_stem}.txt"

with open(file_path, "a", encoding="utf-8") as f:
    for result in o["results"]:
        f.write(result["trackName"] + "\n")
        