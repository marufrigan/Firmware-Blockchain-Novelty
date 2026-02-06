# Usage Guide - Firmware Blockchain System

## Table of Contents
1. [Register Firmware for Different Devices](#1-register-firmware-for-different-devices)
2. [Verify Firmware Integrity](#2-verify-firmware-integrity)
3. [Test Rollback Protection](#3-test-rollback-protection)
4. [Monitor Events on Etherscan](#4-monitor-events-on-etherscan)

---

## 1. Register Firmware for Different Devices

### Step-by-Step:

**Step 1: Compute the firmware hash**
```bash
cd python
python3 compute_hash.py ../firmware/device_firmware_v1.bin
```

**Step 2: Copy the hash** (it will look like: `17857edaba8e5122f732904166fc657fcc9853bdb80e986303478c255168cad1`)

**Step 3: Register the firmware**
```bash
python3 register_firmware.py "DEVICE-001" 1 "paste_hash_here"
```

### Examples for Different Devices:

```bash
# Register firmware for Device 1, Version 1
python3 register_firmware.py "DEVICE-001" 1 "17857edaba8e5122f732904166fc657fcc9853bdb80e986303478c255168cad1"

# Register firmware for Device 2, Version 1
python3 register_firmware.py "DEVICE-002" 1 "17857edaba8e5122f732904166fc657fcc9853bdb80e986303478c255168cad1"

# Register firmware for Device 3, Version 1
python3 register_firmware.py "DEVICE-003" 1 "17857edaba8e5122f732904166fc657fcc9853bdb80e986303478c255168cad1"

# Register a new version for Device 1 (must be higher than current)
python3 register_firmware.py "DEVICE-001" 2 "fd255f8da8c174c8ced95fb8abd52bf8126a7fe0d2d7bdadb84cffb95f6dca08"
```

### Important Notes:
- **Device ID**: Can be any string (e.g., "DEVICE-001", "IoT-Sensor-42", "RaspberryPi-01")
- **Version**: Must be a number, and must be higher than the current latest version for that device
- **Hash**: Must be 64 hex characters (32 bytes)

---

## 2. Verify Firmware Integrity

### Step-by-Step:

**Step 1: Compute hash of the firmware you want to verify**
```bash
python3 compute_hash.py ../firmware/device_firmware_v1.bin
```

**Step 2: Verify against blockchain**
```bash
python3 verify_firmware.py "DEVICE-001" 1 "paste_hash_here"
```

### Example Scenarios:

#### Scenario A: Valid Firmware (Should Pass)
```bash
# Verify firmware v1 for Device 1 (if it's the latest or equal to latest)
python3 verify_firmware.py "DEVICE-001" 1 "17857edaba8e5122f732904166fc657fcc9853bdb80e986303478c255168cad1"
```
**Expected Output:** VERIFICATION PASSED

#### Scenario B: Tampered Firmware (Should Fail)
```bash
# First, compute hash of tampered firmware
python3 compute_hash.py ../firmware/device_firmware_v1_tampered.bin

# Then verify (will fail because hash doesn't match)
python3 verify_firmware.py "DEVICE-001" 1 "tampered_hash_here"
```
**Expected Output:** VERIFICATION FAILED (hash mismatch)

#### Scenario C: Verify Latest Version
```bash
# Verify the latest registered version
python3 verify_firmware.py "DEVICE-001" 2 "fd255f8da8c174c8ced95fb8abd52bf8126a7fe0d2d7bdadb84cffb95f6dca08"
```
**Expected Output:** VERIFICATION PASSED

---

## 3. Test Rollback Protection

### What is Rollback Protection?
Rollback protection prevents downgrading to older firmware versions. Once you register version 2, you cannot verify version 1.

### Step-by-Step Test:

**Step 1: Register Version 1**
```bash
python3 register_firmware.py "DEVICE-001" 1 "hash_v1"
```

**Step 2: Register Version 2**
```bash
python3 register_firmware.py "DEVICE-001" 2 "hash_v2"
```

**Step 3: Try to Verify Version 1 (Should be Blocked)**
```bash
python3 verify_firmware.py "DEVICE-001" 1 "hash_v1"
```
**Expected Output:** ROLLBACK ATTEMPT DETECTED - Blocked!

**Step 4: Verify Version 2 (Should Pass)**
```bash
python3 verify_firmware.py "DEVICE-001" 2 "hash_v2"
```
**Expected Output:** VERIFICATION PASSED

### Complete Test Script:

```bash
# 1. Compute hashes
python3 compute_hash.py ../firmware/device_firmware_v1.bin
# Copy hash_v1

python3 compute_hash.py ../firmware/device_firmware_v2.bin
# Copy hash_v2

# 2. Register v1
python3 register_firmware.py "TEST-DEVICE" 1 "hash_v1"

# 3. Register v2
python3 register_firmware.py "TEST-DEVICE" 2 "hash_v2"

# 4. Try to verify v1 (should be blocked)
python3 verify_firmware.py "TEST-DEVICE" 1 "hash_v1"
# Expected: ROLLBACK BLOCKED

# 5. Verify v2 (should pass)
python3 verify_firmware.py "TEST-DEVICE" 2 "hash_v2"
# Expected: VERIFICATION PASSED
```

---

## 4. Monitor Events on Etherscan

### What are Events?
Events are logs emitted by smart contracts. They provide an audit trail of all operations:
- `FirmwareRegistered`: When firmware is registered
- `FirmwareVerified`: When firmware is verified
- `RollbackAttempted`: When a rollback attempt is detected

### How to View Events:

#### Method 1: View on Etherscan Website

1. **Go to your contract on Etherscan:**
   ```
   https://sepolia.etherscan.io/address/0x71fCCd1aE66CD4F0723a408D41F50167261BAE03
   ```

2. **Click on "Events" tab** (or "Logs" tab)

3. **You'll see all events:**
   - Filter by event type (FirmwareRegistered, FirmwareVerified, RollbackAttempted)
   - See device IDs, versions, hashes, timestamps
   - See who performed each action

#### Method 2: View Specific Transaction Events

1. **Get transaction hash** from your script output:
   ```
   Transaction Hash: 1e73b0a2a2dc9e4a9972e6285adfa3827416dc888418e03b85d1b11bccf3a4ce
   ```

2. **View on Etherscan:**
   ```
   https://sepolia.etherscan.io/tx/1e73b0a2a2dc9e4a9972e6285adfa3827416dc888418e03b85d1b11bccf3a4ce
   ```

3. **Click "Logs" tab** to see events emitted by that transaction

#### Method 3: Filter Events by Device

1. **On Etherscan contract page**, go to "Events" tab
2. **Use filters:**
   - Event: Select "FirmwareRegistered" or "FirmwareVerified"
   - Topics: Enter your device ID hash (bytes32)
   - Click "Apply"

#### Method 4: View All Your Account's Transactions

1. **Go to your account on Etherscan:**
   ```
   https://sepolia.etherscan.io/address/0x7B9BcD6a8088DD90bD7b4470E55c38D451F541B1
   ```

2. **Click "Internal Txns" or "Token Transfers"** to see all interactions

### Understanding Event Data:

**FirmwareRegistered Event:**
- `deviceId`: The device identifier (as bytes32)
- `version`: Firmware version number
- `firmwareHash`: Hash of the firmware
- `registeredBy`: Address that registered it
- `timestamp`: Block timestamp

**FirmwareVerified Event:**
- `deviceId`: The device identifier
- `version`: Firmware version verified
- `firmwareHash`: Hash that was verified
- `isValid`: True if hash matched, False if not
- `rollbackBlocked`: True if blocked due to rollback
- `verifiedBy`: Address that performed verification
- `timestamp`: Block timestamp

**RollbackAttempted Event:**
- `deviceId`: The device identifier
- `attemptedVersion`: Version that was attempted
- `currentLatestVersion`: Current latest version
- `attemptedBy`: Address that attempted rollback
- `timestamp`: Block timestamp

---

## Quick Reference Commands

### Register Firmware
```bash
cd python
python3 compute_hash.py <firmware_file>
python3 register_firmware.py "<device_id>" <version> "<hash>"
```

### Verify Firmware
```bash
python3 compute_hash.py <firmware_file>
python3 verify_firmware.py "<device_id>" <version> "<hash>"
```

### Useful Links
- **Contract Address:** 0x71fCCd1aE66CD4F0723a408D41F50167261BAE03
- **Contract on Etherscan:** https://sepolia.etherscan.io/address/0x71fCCd1aE66CD4F0723a408D41F50167261BAE03
- **Your Account:** 0x7B9BcD6a8088DD90bD7b4470E55c38D451F541B1
- **Account on Etherscan:** https://sepolia.etherscan.io/address/0x7B9BcD6a8088DD90bD7b4470E55c38D451F541B1

---

## Troubleshooting

### "Version must be higher than current latest version"
- **Solution:** Check current latest version, then register with a higher number

### "Transaction failed"
- **Solution:** Check you have enough Sepolia ETH for gas fees

### "Hash doesn't match"
- **Solution:** Make sure you're using the correct hash for the firmware file

### "Version does not exist"
- **Solution:** Register the firmware version first before verifying

---

## Example Workflow

```bash
# 1. Create/update firmware file
echo "New firmware v3" > firmware/my_device_v3.bin

# 2. Compute hash
python3 compute_hash.py ../firmware/my_device_v3.bin
# Output: abc123def456...

# 3. Register on blockchain
python3 register_firmware.py "MY-DEVICE" 3 "abc123def456..."

# 4. Later, verify the firmware
python3 compute_hash.py ../firmware/my_device_v3.bin
# Output: abc123def456... (should match)

# 5. Verify on blockchain
python3 verify_firmware.py "MY-DEVICE" 3 "abc123def456..."
# Expected: VERIFICATION PASSED
```
