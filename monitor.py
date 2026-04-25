import os
import hashlib
import time

def hash_file(path):
    h = hashlib.md5()
    with open(path, 'rb') as f:
        h.update(f.read())
    return h.hexdigest()

def scan(directory):
    file_hashes = {}
    for root, _, files in os.walk(directory):
        for f in files:
            path = os.path.join(root, f)
            try:
                file_hashes[path] = hash_file(path)
            except:
                pass
    return file_hashes

directory = input("Enter directory to monitor: ")
baseline = scan(directory)

print("Monitoring started...")

while True:
    time.sleep(5)
    current = scan(directory)
    for file in baseline:
        if file in current:
            if baseline[file] != current[file]:
                print(f"ALERT! File modified: {file}")
        else:
            print(f"ALERT! File deleted: {file}")
    for file in current:
        if file not in baseline:
            print(f"ALERT! New file added: {file}")
    baseline = current
