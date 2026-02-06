"""
Firmware Hash Calculator
========================
This script computes the SHA-256 hash of a firmware binary file.
The hash is used to verify firmware integrity on the blockchain.

Usage:
    python3 compute_hash.py <firmware_file_path>
    
Example:
    python3 compute_hash.py ../firmware/device_firmware_v1.bin
"""

import sys
import hashlib
import os

def compute_firmware_hash(file_path):
    """
    Compute SHA-256 hash of a firmware file.
    
    Args:
        file_path (str): Path to the firmware binary file
        
    Returns:
        str: Hexadecimal representation of the SHA-256 hash
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Firmware file not found: {file_path}")
    
    sha256_hash = hashlib.sha256()
    
    # Read file in chunks to handle large files efficiently
    with open(file_path, "rb") as f:
        # Read file in 64KB chunks
        for byte_block in iter(lambda: f.read(65536), b""):
            sha256_hash.update(byte_block)
    
    return sha256_hash.hexdigest()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 compute_hash.py <firmware_file_path>")
        print("\nExample:")
        print("  python3 compute_hash.py ../firmware/device_firmware_v1.bin")
        sys.exit(1)
    
    file_path = sys.argv[1]
    
    try:
        print(f"Computing hash for: {file_path}")
        hash_value = compute_firmware_hash(file_path)
        
        print(f"\n{'='*60}")
        print(f"Firmware Hash (SHA-256):")
        print(f"{hash_value}")
        print(f"{'='*60}\n")
        
        print("Copy this hash value to use in register_firmware.py")
        
    except FileNotFoundError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"ERROR: Failed to compute hash - {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
