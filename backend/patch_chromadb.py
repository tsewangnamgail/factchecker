#!/usr/bin/env python3
"""
Patch script to fix chromadb build issue on macOS.
This patches the chroma-hnswlib setup.py to remove -march=native flag.
"""
import os
import sys
import shutil
import subprocess
import tempfile
from pathlib import Path

def patch_hnswlib_setup():
    """Patch chroma-hnswlib setup.py to remove -march=native flag."""
    # Find the chroma-hnswlib source directory in pip's build cache
    pip_cache = Path.home() / ".cache" / "pip"
    build_dir = None
    
    # Look for chroma-hnswlib in the build directory
    for root, dirs, files in os.walk(pip_cache):
        if "chroma-hnswlib" in root or "hnswlib" in root:
            setup_py = os.path.join(root, "setup.py")
            if os.path.exists(setup_py):
                build_dir = root
                break
    
    if not build_dir:
        print("⚠️  chroma-hnswlib source not found in cache. Skipping patch.")
        return False
    
    setup_py_path = os.path.join(build_dir, "setup.py")
    if not os.path.exists(setup_py_path):
        return False
    
    # Read the setup.py file
    with open(setup_py_path, 'r') as f:
        content = f.read()
    
    # Check if already patched
    if "-march=native" not in content:
        print("✅ setup.py already patched or doesn't need patching.")
        return True
    
    # Create backup
    backup_path = setup_py_path + ".backup"
    shutil.copy2(setup_py_path, backup_path)
    
    # Replace -march=native with -march=core2 (safer default for macOS)
    patched_content = content.replace("-march=native", "-march=core2")
    patched_content = patched_content.replace("'-march=native'", "'-march=core2'")
    patched_content = patched_content.replace('"-march=native"', '"-march=core2"')
    
    # Write patched content
    with open(setup_py_path, 'w') as f:
        f.write(patched_content)
    
    print(f"✅ Patched {setup_py_path}")
    return True

if __name__ == "__main__":
    print("🔧 Attempting to patch chroma-hnswlib setup.py...")
    patch_hnswlib_setup()
