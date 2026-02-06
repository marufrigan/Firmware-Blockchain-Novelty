"""
Firmware Registration Script
============================
This script registers a firmware version for a device on the blockchain.

It connects to Sepolia testnet, loads the deployed contract,
and calls registerFirmware() to store the firmware hash.

Usage:
    python3 register_firmware.py <device_id> <version> <firmware_hash>
    
Example:
    python3 register_firmware.py "DEVICE-001" 1 "a1b2c3d4e5f6..."
"""

import os
import sys
from dotenv import load_dotenv
from web3 import Web3

# Load environment variables
load_dotenv()

# Contract ABI (Application Binary Interface)
# This tells Web3.py how to interact with the contract
# Updated to match the deployed contract which uses bytes32 for deviceId
FIRMWARE_REGISTRY_ABI = [
    {
        "inputs": [
            {"internalType": "bytes32", "name": "deviceId", "type": "bytes32"},
            {"internalType": "uint256", "name": "version", "type": "uint256"},
            {"internalType": "bytes32", "name": "firmwareHash", "type": "bytes32"}
        ],
        "name": "registerFirmware",
        "outputs": [],
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "inputs": [
            {"internalType": "bytes32", "name": "deviceId", "type": "bytes32"}
        ],
        "name": "getLatestVersion",
        "outputs": [{"internalType": "uint256", "name": "", "type": "uint256"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [
            {"internalType": "string", "name": "deviceIdString", "type": "string"}
        ],
        "name": "deviceIdFromString",
        "outputs": [{"internalType": "bytes32", "name": "", "type": "bytes32"}],
        "stateMutability": "pure",
        "type": "function"
    },
    {
        "anonymous": False,
        "inputs": [
            {"indexed": True, "internalType": "bytes32", "name": "deviceId", "type": "bytes32"},
            {"indexed": True, "internalType": "uint256", "name": "version", "type": "uint256"},
            {"indexed": False, "internalType": "bytes32", "name": "firmwareHash", "type": "bytes32"},
            {"indexed": True, "internalType": "address", "name": "registeredBy", "type": "address"},
            {"indexed": False, "internalType": "uint256", "name": "timestamp", "type": "uint256"}
        ],
        "name": "FirmwareRegistered",
        "type": "event"
    }
]

def get_web3_connection():
    """Connect to Sepolia testnet via Infura."""
    rpc_url = os.getenv("SEPOLIA_RPC_URL")
    
    if not rpc_url:
        print("ERROR: SEPOLIA_RPC_URL not found in .env")
        print("Fix: open .env and add SEPOLIA_RPC_URL=https://sepolia.infura.io/v3/YOUR_KEY")
        raise SystemExit(1)
    
    w3 = Web3(Web3.HTTPProvider(rpc_url))
    
    if not w3.is_connected():
        print("ERROR: Failed to connect to Sepolia testnet")
        print("Check your Infura key and network connection")
        raise SystemExit(1)
    
    return w3

def get_contract_address():
    """Get the deployed contract address from environment variable."""
    address = os.getenv("CONTRACT_ADDRESS")
    
    if not address:
        print("ERROR: CONTRACT_ADDRESS not found in .env")
        print("\nTo fix this:")
        print("1. Deploy the contract using Remix (see instructions)")
        print("2. Copy the deployed contract address")
        print("3. Add to .env: CONTRACT_ADDRESS=0x...")
        raise SystemExit(1)
    
    # Validate address format
    if not Web3.is_address(address):
        print(f"ERROR: Invalid contract address format: {address}")
        print("Address should start with 0x and be 42 characters long")
        raise SystemExit(1)
    
    return Web3.to_checksum_address(address)

def get_account():
    """Get the account address and private key from environment variables."""
    account_address = os.getenv("ACCOUNT_ADDRESS")
    private_key = os.getenv("PRIVATE_KEY")
    
    if not account_address or not private_key:
        print("ERROR: ACCOUNT_ADDRESS or PRIVATE_KEY not found in .env")
        print("\nTo fix this:")
        print("1. Get your MetaMask account address")
        print("2. Export your private key from MetaMask (Settings > Security & Privacy > Show Private Key)")
        print("3. Add to .env:")
        print("   ACCOUNT_ADDRESS=0x...")
        print("   PRIVATE_KEY=0x...")
        print("\nWARNING: Never share your private key or commit it to git!")
        raise SystemExit(1)
    
    return Web3.to_checksum_address(account_address), private_key

def register_firmware(device_id, version, firmware_hash_hex):
    """
    Register a firmware version on the blockchain.
    
    Args:
        device_id (str): Unique device identifier
        version (int): Firmware version number
        firmware_hash_hex (str): Hexadecimal firmware hash
    """
    print("="*60)
    print("FIRMWARE REGISTRATION")
    print("="*60)
    
    # Connect to blockchain
    w3 = get_web3_connection()
    print(f"Connected to Sepolia (Chain ID: {w3.eth.chain_id})")
    
    # Get contract and account
    contract_address = get_contract_address()
    account_address, private_key = get_account()
    
    print(f"Contract Address: {contract_address}")
    print(f"Account Address: {account_address}")
    
    # Check account balance
    balance = w3.eth.get_balance(account_address)
    balance_eth = w3.from_wei(balance, "ether")
    print(f"Account Balance: {balance_eth:.6f} ETH")
    
    if balance == 0:
        print("\nWARNING: Account has no ETH. You need Sepolia testnet ETH to pay for gas.")
        print("Get free testnet ETH from: https://sepoliafaucet.com/")
        raise SystemExit(1)
    
    # Create contract instance
    contract = w3.eth.contract(address=contract_address, abi=FIRMWARE_REGISTRY_ABI)
    
    # Convert deviceId string to bytes32 (using keccak256 hash)
    device_id_bytes32 = Web3.keccak(text=device_id)
    print(f"Device ID (bytes32): {device_id_bytes32.hex()}")
    
    # Convert hex hash to bytes32
    try:
        firmware_hash_bytes = bytes.fromhex(firmware_hash_hex.replace("0x", ""))
        if len(firmware_hash_bytes) != 32:
            raise ValueError("Firmware hash must be 32 bytes (64 hex characters)")
        firmware_hash = Web3.to_bytes(hexstr=firmware_hash_hex)
    except Exception as e:
        print(f"ERROR: Invalid firmware hash format: {e}")
        print("Hash should be 64 hex characters (32 bytes)")
        raise SystemExit(1)
    
    # Check current latest version
    try:
        current_latest = contract.functions.getLatestVersion(device_id_bytes32).call()
        print(f"\nCurrent Latest Version for {device_id}: {current_latest}")
        
        if int(version) <= current_latest:
            print(f"\nERROR: Version {version} must be higher than current latest ({current_latest})")
            print("This is anti-rollback protection - you cannot register an older version")
            raise SystemExit(1)
    except Exception as e:
        print(f"Warning: Could not check latest version: {e}")
    
    # Prepare transaction
    print(f"\nRegistering firmware:")
    print(f"  Device ID: {device_id}")
    print(f"  Version: {version}")
    print(f"  Hash: {firmware_hash_hex}")
    
    # Build transaction
    try:
        nonce = w3.eth.get_transaction_count(account_address)
        
        transaction = contract.functions.registerFirmware(
            device_id_bytes32,
            int(version),
            firmware_hash
        ).build_transaction({
            "from": account_address,
            "nonce": nonce,
            "gas": 200000,  # Gas limit
            "gasPrice": w3.eth.gas_price,
        })
        
        # Sign transaction
        signed_txn = w3.eth.account.sign_transaction(transaction, private_key)
        
        # Send transaction
        print("\nSending transaction to blockchain...")
        # Handle different Web3.py versions
        if hasattr(signed_txn, 'rawTransaction'):
            raw_tx = signed_txn.rawTransaction
        elif hasattr(signed_txn, 'raw_transaction'):
            raw_tx = signed_txn.raw_transaction
        else:
            # For Web3.py v7+, try accessing as bytes
            raw_tx = bytes(signed_txn)
        tx_hash = w3.eth.send_raw_transaction(raw_tx)
        print(f"Transaction Hash: {tx_hash.hex()}")
        
        # Wait for transaction receipt
        print("Waiting for transaction confirmation...")
        receipt = w3.eth.wait_for_transaction_receipt(tx_hash, timeout=120)
        
        if receipt.status == 1:
            print(f"Transaction confirmed in block: {receipt.blockNumber}")
            print(f"Gas used: {receipt.gasUsed:,}")
            print("\n" + "="*60)
            print("SUCCESS: Firmware registered on blockchain!")
            print("="*60)
        else:
            print("ERROR: Transaction failed")
            raise SystemExit(1)
            
    except Exception as e:
        print(f"\nERROR: Transaction failed - {e}")
        if "Version must be higher" in str(e):
            print("\nThis error means you're trying to register a version that's not higher")
            print("than the current latest version (anti-rollback protection).")
        raise SystemExit(1)

def main():
    if len(sys.argv) != 4:
        print("Usage: python3 register_firmware.py <device_id> <version> <firmware_hash>")
        print("\nExample:")
        print('  python3 register_firmware.py "DEVICE-001" 1 "a1b2c3d4e5f6789012345678901234567890123456789012345678901234567890"')
        print("\nTo compute firmware hash first, use:")
        print("  python3 compute_hash.py <firmware_file>")
        sys.exit(1)
    
    device_id = sys.argv[1]
    version = sys.argv[2]
    firmware_hash = sys.argv[3]
    
    try:
        register_firmware(device_id, version, firmware_hash)
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\nFatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
