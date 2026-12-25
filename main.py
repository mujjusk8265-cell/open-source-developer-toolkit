import os
import hashlib
from collections import Counter


def analyze_text(text):
    words = text.split()
    return {
        "words": len(words),
        "characters": len(text),
        "lines": len(text.splitlines())
    }


def organize_files(folder):
    for filename in os.listdir(folder):
        path = os.path.join(folder, filename)

        if os.path.isfile(path):
            extension = filename.split(".")[-1].lower()
            category = extension if "." in filename else "other"

            destination = os.path.join(folder, category)
            os.makedirs(destination, exist_ok=True)

            new_path = os.path.join(destination, filename)
            if not os.path.exists(new_path):
                os.rename(path, new_path)


def find_duplicates(folder):
    hashes = {}

    for filename in os.listdir(folder):
        path = os.path.join(folder, filename)

        if os.path.isfile(path):
            with open(path, "rb") as file:
                digest = hashlib.sha256(file.read()).hexdigest()

            hashes.setdefault(digest, []).append(filename)

    return {
        digest: files
        for digest, files in hashes.items()
        if len(files) > 1
    }


if __name__ == "__main__":
    print("Open Source Developer Toolkit")
    print("1. Analyze text")
    print("2. Organize files")
    print("3. Find duplicate files")
