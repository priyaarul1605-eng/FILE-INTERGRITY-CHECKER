import hashlib
import os
import json
import time
# Folder to monitor (change this path if needed)
MONITOR_FOLDER = "monitor_folder"
# File to store baseline hashes
HASH_FILE = "hash_records.json"
def calculate_hash(file_path):
    """Calculate SHA-256 hash of a file"""
    sha256 = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            while chunk := f.read(4096):
                sha256.update(chunk)
        return sha256.hexdigest()
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return None
def scan_files(folder):
    """Scan all files in folder and calculate hashes"""
    file_hashes = {}
    for root, _, files in os.walk(folder):
        for name in files:
            path = os.path.join(root, name)
            file_hash = calculate_hash(path)
            if file_hash:
                file_hashes[path] = file_hash
    return file_hashes
def save_hashes(hashes):
    """Save hashes to JSON file"""
    with open(HASH_FILE, "w") as f:
        json.dump(hashes, f, indent=4)
def load_hashes():
    """Load stored hashes"""
    if not os.path.exists(HASH_FILE):
        return {}
    with open(HASH_FILE, "r") as f:
        return json.load(f)
def compare_hashes(old_hashes, new_hashes):
    """Compare old and new hashes"""
    print("\nChecking for file changes...")
    for file in new_hashes:
        if file not in old_hashes:
            print(f"[NEW FILE] {file}")
        elif old_hashes[file] != new_hashes[file]:
            print(f"[MODIFIED] {file}")
    for file in old_hashes:
        if file not in new_hashes:
            print(f"[DELETED] {file}")
def main():
    if not os.path.exists(MONITOR_FOLDER):
        os.makedirs(MONITOR_FOLDER)
    print("Starting File Integrity Monitor...")
    old_hashes = load_hashes()
    while True:
        new_hashes = scan_files(MONITOR_FOLDER)
        if old_hashes:
            compare_hashes(old_hashes, new_hashes)
        else:
            print("Creating baseline hash records...")
        save_hashes(new_hashes)
        old_hashes = new_hashes
        time.sleep(10)  # Scan every 10 seconds
if __name__ == "__main__":
    main()
