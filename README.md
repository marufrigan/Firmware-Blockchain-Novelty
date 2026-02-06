# Firmware Blockchain Integrity Verification System

A research prototype for verifying firmware integrity using Ethereum blockchain with anti-rollback protection.

## Features

- **Device ID Support**: Track firmware for multiple devices
- **Firmware Versioning**: Store multiple firmware versions per device
- **Anti-Rollback Protection**: Block attempts to downgrade to older firmware versions
- **On-Chain Audit Events**: All operations emit events for audit trail
- **Software-Only Solution**: No hardware requirements (no TPM, no ZK proofs)

## Project Structure

```
firmware-blockchain-novelty/
├── Contracts/
│   └── FirmwareRegistry.sol    # Smart contract
├── python/
│   ├── compute_hash.py         # Compute firmware hash
│   ├── register_firmware.py    # Register firmware on blockchain
│   ├── verify_firmware.py      # Verify firmware integrity
│   └── test_connection.py       # Test blockchain connection
├── firmware/
│   └── (sample firmware files for testing)
└── .env                        # Environment variables (not in git)
```

## Prerequisites

- Python 3.x
- MetaMask browser extension
- Sepolia testnet ETH (free from faucets)
- Infura account (free tier works)

## Setup Instructions

### 1. Install Python Dependencies

```bash
pip3 install web3 python-dotenv
```

### 2. Configure Environment Variables

Create or edit `.env` file in the project root:

```env
# Infura RPC URL (get from https://infura.io)
SEPOLIA_RPC_URL=https://sepolia.infura.io/v3/YOUR_INFURA_KEY

# MetaMask Account (get from MetaMask)
ACCOUNT_ADDRESS=0xYourMetaMaskAddress

# MetaMask Private Key (export from MetaMask: Settings > Security & Privacy > Show Private Key)
PRIVATE_KEY=0xYourPrivateKey

# Contract Address (add this after deploying the contract)
CONTRACT_ADDRESS=0x...
```

**SECURITY WARNING**: Never commit your `.env` file to git! It contains your private key.

### 3. Get Sepolia Testnet ETH

1. Go to https://sepoliafaucet.com/
2. Enter your MetaMask address
3. Request testnet ETH (you'll need it to pay for gas fees)

---

## Step-by-Step Guide

### STEP 1: Understand the Smart Contract

The `FirmwareRegistry.sol` contract provides these functions:

#### `registerFirmware(deviceId, version, firmwareHash)`
- **Purpose**: Register a new firmware version for a device
- **Requirements**: 
  - Version must be higher than current latest version (anti-rollback)
  - Firmware hash must not be empty
- **Emits**: `FirmwareRegistered` event

#### `verifyFirmware(deviceId, version, firmwareHash)`
- **Purpose**: Verify if a firmware hash matches the registered hash
- **Checks**:
  - Hash matches registered hash
  - Version is not a rollback (not older than latest)
- **Returns**: `true` if valid, `false` if invalid or blocked
- **Emits**: `FirmwareVerified` or `RollbackAttempted` events

#### `getLatestVersion(deviceId)`
- **Purpose**: Get the latest firmware version for a device
- **Returns**: Version number (0 if none registered)

#### `getFirmwareInfo(deviceId, version)`
- **Purpose**: Get all information about a specific firmware version
- **Returns**: Hash, version, timestamp, registered by, exists flag

---

### STEP 2: Deploy the Smart Contract

#### 2.1 Open Remix IDE

1. Go to https://remix.ethereum.org/
2. Create a new file: `FirmwareRegistry.sol`
3. Copy the entire contents of `Contracts/FirmwareRegistry.sol` into Remix

#### 2.2 Compile the Contract

1. Click on "Solidity Compiler" tab (left sidebar)
2. Select compiler version: `0.8.20` or higher
3. Click "Compile FirmwareRegistry.sol"
4. You should see a green checkmark if compilation succeeds

#### 2.3 Deploy to Sepolia

1. Click on "Deploy & Run Transactions" tab (left sidebar)
2. Select "Injected Provider - MetaMask" as the environment
3. Make sure MetaMask is connected to **Sepolia Testnet**
   - If not, switch network in MetaMask
4. Select the contract: `FirmwareRegistry`
5. Click "Deploy"
6. MetaMask will pop up - click "Confirm" to approve the transaction
7. Wait for deployment (usually 10-30 seconds)

#### 2.4 Copy the Contract Address

1. After deployment, you'll see the contract in "Deployed Contracts" section
2. Click the copy icon next to the contract address
3. It looks like: `0x1234567890abcdef...`
4. Add this to your `.env` file:
   ```
   CONTRACT_ADDRESS=0x1234567890abcdef...
   ```

---

### STEP 3: Create Sample Firmware Files

For testing, create sample firmware files:

```bash
# Create sample firmware v1
echo "Firmware Version 1.0 - Device Firmware Binary Data" > firmware/device_firmware_v1.bin

# Create sample firmware v2
echo "Firmware Version 2.0 - Device Firmware Binary Data - Updated" > firmware/device_firmware_v2.bin

# Create a modified/tampered version
echo "Firmware Version 1.0 - TAMPERED DATA" > firmware/device_firmware_v1_tampered.bin
```

---

### STEP 4: Compute Firmware Hash

Before registering firmware, compute its hash:

```bash
cd python
python3 compute_hash.py ../firmware/device_firmware_v1.bin
```

**Output Example:**
```
Computing hash for: ../firmware/device_firmware_v1.bin

============================================================
Firmware Hash (SHA-256):
a1b2c3d4e5f6789012345678901234567890123456789012345678901234567890
============================================================

Copy this hash value to use in register_firmware.py
```

**Copy this hash** - you'll need it for registration.

---

### STEP 5: Register Firmware on Blockchain

Register the firmware version for a device:

```bash
python3 register_firmware.py "DEVICE-001" 1 "a1b2c3d4e5f6789012345678901234567890123456789012345678901234567890"
```

**Parameters:**
- `"DEVICE-001"`: Device identifier (can be any string)
- `1`: Version number (must be 1 for first registration)
- `"a1b2c3..."`: The firmware hash from Step 4

**Expected Output:**
```
============================================================
FIRMWARE REGISTRATION
============================================================
Connected to Sepolia (Chain ID: 11155111)
Contract Address: 0x...
Account Address: 0x...
Account Balance: 0.100000 ETH

Current Latest Version for DEVICE-001: 0

Registering firmware:
  Device ID: DEVICE-001
  Version: 1
  Hash: a1b2c3d4e5f6789012345678901234567890123456789012345678901234567890

Sending transaction to blockchain...
Transaction Hash: 0x...
Waiting for transaction confirmation...
Transaction confirmed in block: 12345678
Gas used: 150,000

============================================================
SUCCESS: Firmware registered on blockchain!
============================================================
```

**Register Version 2:**
```bash
# Compute hash for v2
python3 compute_hash.py ../firmware/device_firmware_v2.bin

# Register v2 (version must be > 1)
python3 register_firmware.py "DEVICE-001" 2 "hash_from_v2_here"
```

---

### STEP 6: Verify Firmware Integrity

Verify that a firmware file matches what's registered on the blockchain:

```bash
# First compute the hash of the firmware you want to verify
python3 compute_hash.py ../firmware/device_firmware_v1.bin

# Then verify it
python3 verify_firmware.py "DEVICE-001" 1 "hash_from_above"
```

#### Scenario 1: Valid Firmware (Passes)
```
============================================================
FIRMWARE VERIFICATION
============================================================
Connected to Sepolia (Chain ID: 11155111)
Contract Address: 0x...
Account Address: 0x...

Latest Registered Version for DEVICE-001: 2

Registered Hash: a1b2c3d4e5f6789012345678901234567890123456789012345678901234567890
Provided Hash:   a1b2c3d4e5f6789012345678901234567890123456789012345678901234567890

Verifying firmware:
  Device ID: DEVICE-001
  Version: 1
  Hash: a1b2c3d4e5f6789012345678901234567890123456789012345678901234567890

Sending verification transaction...
Transaction Hash: 0x...
Waiting for transaction confirmation...
Transaction confirmed in block: 12345679

============================================================
VERIFICATION PASSED
============================================================

The firmware hash matches the registered hash on the blockchain.
The firmware is authentic and has not been tampered with.
```

#### Scenario 2: Tampered Firmware (Fails)
```
============================================================
VERIFICATION FAILED
============================================================

The firmware hash does NOT match the registered hash.
The firmware may have been tampered with or is incorrect.
```

#### Scenario 3: Rollback Attempt (Blocked)
```
============================================================
FIRMWARE VERIFICATION
============================================================
...

Latest Registered Version for DEVICE-001: 2

WARNING: Version 1 is older than latest (2)
This will be blocked as a rollback attempt!

...

ROLLBACK ATTEMPT DETECTED
   Attempted Version: 1
   Current Latest: 2
   Blocked by: Anti-rollback protection

============================================================
VERIFICATION BLOCKED: ROLLBACK ATTEMPT
============================================================

The firmware version you're trying to verify is older than
the latest registered version. This is blocked to prevent
downgrade attacks (anti-rollback protection).
```

---

## How It Works (Simple Explanation)

### Registration Flow

1. **Compute Hash**: Calculate SHA-256 hash of firmware binary
2. **Register**: Send transaction to blockchain with device ID, version, and hash
3. **Validation**: Contract checks version is higher than current latest
4. **Storage**: Contract stores hash and updates latest version
5. **Event**: `FirmwareRegistered` event is emitted

### Verification Flow

1. **Compute Hash**: Calculate SHA-256 hash of firmware to verify
2. **Verify**: Send transaction to blockchain with device ID, version, and hash
3. **Checks**:
   - Does this version exist?
   - Is hash correct?
   - Is this a rollback attempt? (version < latest)
4. **Result**: Returns true/false and emits event

### Anti-Rollback Protection

- When you register version 2, version 1 becomes "old"
- If someone tries to verify version 1 after version 2 exists, it's blocked
- This prevents downgrade attacks where attackers try to install vulnerable older firmware

---

## Testing Scenarios

### Test 1: Register and Verify Valid Firmware
```bash
# Register v1
python3 compute_hash.py ../firmware/device_firmware_v1.bin
python3 register_firmware.py "DEVICE-001" 1 "<hash>"

# Verify v1 (should pass)
python3 verify_firmware.py "DEVICE-001" 1 "<hash>"
```

### Test 2: Detect Tampered Firmware
```bash
# Register v1
python3 register_firmware.py "DEVICE-001" 1 "<hash_v1>"

# Try to verify tampered version (should fail)
python3 compute_hash.py ../firmware/device_firmware_v1_tampered.bin
python3 verify_firmware.py "DEVICE-001" 1 "<tampered_hash>"
```

### Test 3: Test Anti-Rollback Protection
```bash
# Register v1
python3 register_firmware.py "DEVICE-001" 1 "<hash_v1>"

# Register v2
python3 register_firmware.py "DEVICE-001" 2 "<hash_v2>"

# Try to verify v1 (should be blocked as rollback)
python3 verify_firmware.py "DEVICE-001" 1 "<hash_v1>"
```

### Test 4: Multiple Devices
```bash
# Register firmware for different devices
python3 register_firmware.py "DEVICE-001" 1 "<hash>"
python3 register_firmware.py "DEVICE-002" 1 "<hash>"
python3 register_firmware.py "DEVICE-003" 1 "<hash>"
```

---

## Troubleshooting

### "Command not found: python"
- Use `python3` instead of `python`
- Or add alias: `alias python=python3` to `~/.zshrc`

### "SEPOLIA_RPC_URL not found"
- Check your `.env` file exists
- Verify the variable name is exactly `SEPOLIA_RPC_URL`
- Make sure you're in the project root directory

### "CONTRACT_ADDRESS not found"
- Deploy the contract first (Step 2)
- Copy the contract address from Remix
- Add it to `.env` file

### "Insufficient funds" or "Account has no ETH"
- Get Sepolia testnet ETH from https://sepoliafaucet.com/
- Make sure MetaMask is on Sepolia network

### "Version must be higher than current latest version"
- You're trying to register a version that's not higher than existing
- Check current latest: Use Remix to call `getLatestVersion(deviceId)`
- Register with a higher version number

### "Transaction failed" or "Reverted"
- Check you have enough ETH for gas
- Verify contract address is correct
- Make sure you're on Sepolia testnet
- Check the error message in Remix transaction details

---

## Security Notes

1. **Private Key Security**: Never share your private key or commit it to git
2. **Testnet Only**: This is for testing only - don't use mainnet
3. **Gas Fees**: Transactions cost gas (paid in ETH) - use testnet ETH
4. **Immutable**: Once deployed, contract code cannot be changed
5. **Public Data**: All data on blockchain is public - don't store sensitive info

---

## Next Steps

- Add more devices and firmware versions
- Monitor events on Etherscan
- Integrate with actual device firmware update process
- Add access control (only authorized addresses can register)
- Implement firmware signing with cryptographic keys

---

## Support

If you encounter issues:
1. Check the error message carefully
2. Verify all `.env` variables are set correctly
3. Ensure you have Sepolia testnet ETH
4. Check that contract is deployed and address is correct
5. Review the troubleshooting section above
