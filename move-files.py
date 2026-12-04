#!/usr/bin/env python3
import os
import shutil

cwd = os.getcwd()

# Check if Kuma-store exists and is empty or not
if os.path.exists('Kuma-store'):
    # Get contents of Kuma-store
    items = [f for f in os.listdir('Kuma-store') if not os.path.basename(f).startswith('.') and f != '..']
    
    # Find any files that are not subfolders (like .gitignore or umbrel-app-store.yml)
    files_to_move = []
    for item in items:
        item_path = os.path.join('Kuma-store', item)
        if os.path.isfile(item_path):
            files_to_move.append(item)
    
    # Move files to root level
    print("=== Arquivos encontrados para mover ===")
    for f in sorted(files_to_move):
        full_path = os.path.join('Kuma-store', f)
        dest_path = os.path.join('.', f)
        shutil.copy(full_path, dest_path)
        print(f"✓ Movi {f} para raiz do repositório")
    
    # Remove the empty Kuma-store folder
    try:
        shutil.rmtree('Kuma-store')
        print("\n✓ Pasta Kuma-store removida!")
    except Exception as e:
        print(f"\n✗ Erro ao remover pasta: {e}")
