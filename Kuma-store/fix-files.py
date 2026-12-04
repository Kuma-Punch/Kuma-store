#!/usr/bin/env python3
import os
import sys

# Directories to check and fix (relative to CWD)
dirs = [
    'kuma-tvheadend-kohaku',
    'kuma-default-umbrel', 
    'sparkles-hello-world'
]

total_fixes = 0

for dir_path in dirs:
    if not os.path.exists(dir_path):
        print(f"Directory not found: {dir_path}")
        continue
    
    # Check for .yml files
    for root, _ , files in os.walk(dir_path):
        for f in ['umbrel-app.yml', 'docker-compose.yml']:
            if f in files and 'new' not in f.lower():
                filepath = os.path.join(root, f)
                with open(filepath, 'rb') as file:
                    content = file.read()
                has_crlf = b'\r\n' in content
                cr_chars = content.count(b'\r')
                if has_crlf:
                    content = content.replace(b'\r\n', b'\n').replace(b'\r', b'\n')
                    total_fixes += 1
                    print(f"Fixed CRLF: {filepath} (removed {cr_chars} CR chars)")
                    with open(filepath, 'wb') as file:
                        file.write(content)

print(f"\nTotal files fixed: {total_fixes}")
sys.exit(0)
