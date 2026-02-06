"""
Firmware Verification Script
=============================
This script verifies a firmware hash against the blockchain registry.

It checks:
1. If the firmware hash matches the registered hash
2. If the version is valid (not a rollback attempt)

Usage:
    python3 verify_firmware.py <device_id> <version> <firmware_hash>
    
Example:
    python3 verify_firmware.py "DEVICE-001" 1 "a1b2c3d4e5f6..."
"""

import os
import sys
from dotenv import load_dotenv
from web3 import Web3

# Load environment variables
load_dotenv()

# Contract ABI - Updated to match deployed contract
FIRMWARE_REGISTRY_ABI = [
    {
        "inputs": [
            {"internalType": "bytes32", "name": "deviceId", "type": "bytes32"},
            {"internalType": "uint256", "name": "version", "type": "uint256"},
            {"internalType": "bytes32", "name": "firmwareHash", "type": "bytes32"}
        ],
        "name": "verifyFirmwareTx",
        "outputs": [{"internalType": "bool", "name": "isValid", "type": "bool"}],
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "inputs": [
            {"internalType": "bytes32", "name": "deviceId", "type": "bytes32"},
            {"internalType": "uint256", "name": "version", "type": "uint256"},
            {"internalType": "bytes32", "name": "firmwareHash", "type": "bytes32"}
        ],
        "name": "verifyFirmwareView",
        "outputs": [
            {"internalType": "bool", "name": "isValid", "type": "bool"},
            {"internalType": "bool", "name": "rollbackBlocked", "type": "bool"}
        ],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [
            {"internalType": "bytes32", "name": "deviceId", "type": "bytes32"},
            {"internalType": "uint256", "name": "version", "type": "uint256"}
        ],
        "name": "getFirmwareInfo",
        "outputs": [
            {"internalType": "bytes32", "name": "firmwareHash", "type": "bytes32"},
            {"internalType": "uint256", "name": "timestamp", "type": "uint256"},
            {"internalType": "address", "name": "registeredBy", "type": "address"},
            {"internalType": "bool", "name": "exists", "type": "bool"}
        ],
        "stateMutability": "view",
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
            {"indexed": False, "internalType": "bool", "name": "isValid", "type": "bool"},
            {"indexed": False, "internalType": "bool", "name": "rollbackBlocked", "type": "bool"},
            {"indexed": True, "internalType": "address", "name": "verifiedBy", "type": "address"},
            {"indexed": False, "internalType": "uint256", "name": "timestamp", "type": "uint256"}
        ],
        "name": "FirmwareVerified",
        "type": "event"
    },
    {
        "anonymous": False,
        "inputs": [
            {"indexed": True, "internalType": "bytes32", "name": "deviceId", "type": "bytes32"},
            {"indexed": False, "internalType": "uint256", "name": "attemptedVersion", "type": "uint256"},
            {"indexed": False, "internalType": "uint256", "name": "currentLatestVersion", "type": "uint256"},
            {"indexed": True, "internalType": "address", "name": "attemptedBy", "type": "address"},
            {"indexed": False, "internalType": "uint256", "name": "timestamp", "type": "uint256"}
        ],
        "name": "RollbackAttempted",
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
    
    return Web3.to_checksum_address(address)

def get_account():
    """Get the account address and private key from environment variables."""
    account_address = os.getenv("ACCOUNT_ADDRESS")
    private_key = os.getenv("PRIVATE_KEY")
    
    if not account_address or not private_key:
        print("ERROR: ACCOUNT_ADDRESS or PRIVATE_KEY not found in .env")
        print("\nTo fix this:")
        print("1. Get your MetaMask account address")
        print("2. Export your private key from MetaMask")
        print("3. Add to .env:")
        print("   ACCOUNT_ADDRESS=0x...")
        print("   PRIVATE_KEY=0x...")
        raise SystemExit(1)
    
    return Web3.to_checksum_address(account_address), private_key

def verify_firmware(device_id, version, firmware_hash_hex):
    """
    Verify a firmware hash against the blockchain registry.
    
    Args:
        device_id (str): Unique device identifier
        version (int): Firmware version number
        firmware_hash_hex (str): Hexadecimal firmware hash to verify
    """
    print("="*60)
    print("FIRMWARE VERIFICATION")
    print("="*60)
    
    # Connect to blockchain
    w3 = get_web3_connection()
    print(f"Connected to Sepolia (Chain ID: {w3.eth.chain_id})")
    
    # Get contract and account
    contract_address = get_contract_address()
    account_address, private_key = get_account()
    
    print(f"Contract Address: {contract_address}")
    print(f"Account Address: {account_address}")
    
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
    
    # Check latest version first (using view function - no gas cost)
    try:
        latest_version = contract.functions.getLatestVersion(device_id_bytes32).call()
        print(f"\nLatest Registered Version for {device_id}: {latest_version}")
        
        if int(version) < latest_version:
            print(f"\nWARNING: Version {version} is older than latest ({latest_version})")
            print("This will be blocked as a rollback attempt!")
    except Exception as e:
        print(f"Note: Could not check latest version: {e}")
    
    # Check if version exists using view function first
    try:
        info = contract.functions.getFirmwareInfo(device_id_bytes32, int(version)).call()
        exists = info[3]  # Last element is the 'exists' boolean
        
        if not exists:
            print(f"\nVERIFICATION FAILED")
            print(f"Reason: Version {version} does not exist for device {device_id}")
            print("\nThis version was never registered on the blockchain.")
            return False
        
        registered_hash = info[0].hex()
        print(f"\nRegistered Hash: {registered_hash}")
        print(f"Provided Hash:   {firmware_hash_hex.replace('0x', '')}")
        
    except Exception as e:
        print(f"Warning: Could not check firmware info: {e}")
    
    # Perform verification
    print(f"\nVerifying firmware:")
    print(f"  Device ID: {device_id}")
    print(f"  Version: {version}")
    print(f"  Hash: {firmware_hash_hex}")
    
    try:
        # Build transaction
        nonce = w3.eth.get_transaction_count(account_address)
        
        transaction = contract.functions.verifyFirmwareTx(
            device_id_bytes32,
            int(version),
            firmware_hash
        ).build_transaction({
            "from": account_address,
            "nonce": nonce,
            "gas": 200000,
            "gasPrice": w3.eth.gas_price,
        })
        
        # Sign transaction
        signed_txn = w3.eth.account.sign_transaction(transaction, private_key)
        
        # Send transaction
        print("\nSending verification transaction...")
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
            
            # Parse events from receipt
            rollback_detected = False
            verification_result = None
            
            for log in receipt.logs:
                try:
                    event = contract.events.RollbackAttempted().process_log(log)
                    rollback_detected = True
                    print(f"\nROLLBACK ATTEMPT DETECTED")
                    print(f"   Attempted Version: {event.args.attemptedVersion}")
                    print(f"   Current Latest: {event.args.currentLatestVersion}")
                    print(f"   Blocked by: Anti-rollback protection")
                    verification_result = False
                    break
                except:
                    pass
                
                try:
                    event = contract.events.FirmwareVerified().process_log(log)
                    verification_result = event.args.isValid
                    if event.args.rollbackBlocked:
                        rollback_detected = True
                except:
                    pass
            
            print("\n" + "="*60)
            if rollback_detected:
                print("VERIFICATION BLOCKED: ROLLBACK ATTEMPT")
                print("="*60)
                print("\nThe firmware version you're trying to verify is older than")
                print("the latest registered version. This is blocked to prevent")
                print("downgrade attacks (anti-rollback protection).")
                return False
            elif verification_result is True:
                print("VERIFICATION PASSED")
                print("="*60)
                print("\nThe firmware hash matches the registered hash on the blockchain.")
                print("The firmware is authentic and has not been tampered with.")
                return True
            elif verification_result is False:
                print("VERIFICATION FAILED")
                print("="*60)
                print("\nThe firmware hash does NOT match the registered hash.")
                print("The firmware may have been tampered with or is incorrect.")
                return False
            else:
                print("VERIFICATION UNKNOWN")
                print("="*60)
                return False
        else:
            print("ERROR: Transaction failed")
            return False
            
    except Exception as e:
        error_msg = str(e)
        if "rollback" in error_msg.lower() or "version must be higher" in error_msg.lower():
            print(f"\nROLLBACK ATTEMPT BLOCKED")
            print("="*60)
            print("\nThe firmware version you're trying to verify is older than")
            print("the latest registered version. This is blocked to prevent")
            print("downgrade attacks (anti-rollback protection).")
            return False
        else:
            print(f"\nERROR: Verification failed - {e}")
            return False

def main():
    if len(sys.argv) != 4:
        print("Usage: python3 verify_firmware.py <device_id> <version> <firmware_hash>")
        print("\nExample:")
        print('  python3 verify_firmware.py "DEVICE-001" 1 "a1b2c3d4e5f6789012345678901234567890123456789012345678901234567890"')
        print("\nTo compute firmware hash first, use:")
        print("  python3 compute_hash.py <firmware_file>")
        sys.exit(1)
    
    device_id = sys.argv[1]
    version = sys.argv[2]
    firmware_hash = sys.argv[3]
    
    try:
        result = verify_firmware(device_id, version, firmware_hash)
        sys.exit(0 if result else 1)
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\nFatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
