# Smart Contract Explanation (Simple English)

This document explains the `FirmwareRegistry.sol` smart contract in very simple terms, function by function.

---

## What is a Smart Contract?

Think of a smart contract like a **digital vending machine**:
- You put something in (send a transaction)
- It follows programmed rules automatically
- It gives you a result (stores data, returns information)
- Everything is recorded on the blockchain (permanent, public record)

---

## Contract Overview

This contract is like a **digital filing cabinet** for firmware:
- Each device has its own folder (identified by `deviceId`)
- Each folder can contain multiple firmware versions
- The contract tracks which version is the latest
- It prevents going backwards to older versions (anti-rollback)

---

## Data Structures

### `FirmwareInfo` Struct
This is like a **file folder** that stores information about one firmware version:

```solidity
struct FirmwareInfo {
    bytes32 firmwareHash;    // The fingerprint of the firmware
    uint256 version;         // Version number (1, 2, 3, etc.)
    uint256 timestamp;       // When it was registered
    address registeredBy;    // Who registered it
}
```

**Simple Explanation:**
- `firmwareHash`: Like a fingerprint - unique identifier for the firmware
- `version`: Version number (higher = newer)
- `timestamp`: When it was added (like a date stamp)
- `registeredBy`: Who added it (like a signature)

### Mappings (Storage)

```solidity
mapping(string => mapping(uint256 => FirmwareInfo)) public firmwareRegistry;
```

**Simple Explanation:**
- This is like a **two-level filing system**
- First level: Device ID (e.g., "DEVICE-001")
- Second level: Version number (e.g., 1, 2, 3)
- Result: You can find firmware info by device + version

```solidity
mapping(string => uint256) public latestVersion;
```

**Simple Explanation:**
- This tracks the **highest version number** for each device
- Example: If device "DEVICE-001" has versions 1, 2, and 3, this stores `3`

---

## Events (Audit Trail)

Events are like **log entries** that record what happened:

### `FirmwareRegistered`
**When**: Someone registers a new firmware version
**Records**: Device ID, version, hash, who registered it, when

### `FirmwareVerified`
**When**: Someone verifies a firmware hash
**Records**: Device ID, version, hash, whether it's valid, who verified it, when

### `RollbackAttempted`
**When**: Someone tries to use an older version than the latest
**Records**: Device ID, attempted version, current latest version, who tried it, when

**Why Events Matter:**
- They create a permanent audit trail
- Anyone can see all operations on the blockchain
- Useful for security monitoring and compliance

---

## Functions Explained

### 1. `registerFirmware(deviceId, version, firmwareHash)`

**What it does:**
Registers a new firmware version for a device.

**Step-by-step:**
1. **Check hash is not empty**: Makes sure you provided a valid hash
2. **Get current latest version**: Looks up what's the highest version for this device
3. **Anti-rollback check**: Ensures new version is higher than current latest
   - If current latest is 2, you can only register 3, 4, 5, etc.
   - You CANNOT register 1 or 2 again
4. **Check version doesn't exist**: Makes sure this exact version wasn't already registered
5. **Store the firmware info**: Saves the hash, version, timestamp, and who registered it
6. **Update latest version**: Updates the "latest version" tracker
7. **Emit event**: Records this registration in the blockchain log

**Example:**
```
Device: "DEVICE-001"
Current latest: 2
You try to register version: 3
Result: Success! Version 3 is now the latest

You try to register version: 1
Result: Error! Version 1 is lower than latest (2) - blocked!
```

**Why it's secure:**
- Prevents registering duplicate versions
- Blocks rollback attempts automatically
- Records who did what and when

---

### 2. `verifyFirmware(deviceId, version, firmwareHash)`

**What it does:**
Checks if a firmware hash matches what's registered, and blocks rollback attempts.

**Step-by-step:**
1. **Look up registered firmware**: Gets the stored firmware info for this device + version
2. **Check if version exists**: If version was never registered, return false
3. **Check for rollback**: 
   - Gets current latest version
   - If requested version < latest version → **BLOCK IT!**
   - Emits `RollbackAttempted` event
4. **Compare hashes**: 
   - If provided hash == registered hash → Valid
   - If provided hash != registered hash → Invalid
5. **Emit event**: Records the verification result
6. **Return result**: Returns true (valid) or false (invalid/blocked)

**Example Scenarios:**

**Scenario A: Valid Firmware**
```
Device: "DEVICE-001"
Version: 1
Registered hash: abc123...
Provided hash: abc123...
Latest version: 2
Result: Valid (hash matches, version exists, not a rollback)
```

**Scenario B: Tampered Firmware**
```
Device: "DEVICE-001"
Version: 1
Registered hash: abc123...
Provided hash: xyz789... (different!)
Latest version: 2
Result: Invalid (hash doesn't match)
```

**Scenario C: Rollback Attempt**
```
Device: "DEVICE-001"
Version: 1
Registered hash: abc123...
Provided hash: abc123... (matches)
Latest version: 3 (someone registered v2 and v3)
Result: BLOCKED (version 1 < latest 3 - rollback attempt!)
```

**Why it's secure:**
- Detects tampered firmware (hash mismatch)
- Automatically blocks rollback attempts
- Creates audit trail of all verification attempts

---

### 3. `getFirmwareInfo(deviceId, version)`

**What it does:**
Returns all information about a specific firmware version (read-only, no transaction needed).

**Returns:**
- `firmwareHash`: The registered hash
- `version`: The version number
- `timestamp`: When it was registered
- `registeredBy`: Who registered it
- `exists`: Whether this version exists

**Example:**
```
Input: deviceId="DEVICE-001", version=1
Output:
  Hash: abc123...
  Version: 1
  Timestamp: 1705123456
  Registered by: 0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb
  Exists: true
```

**Why it's useful:**
- Check if a version exists before verifying
- See who registered firmware and when
- No gas cost (read-only function)

---

### 4. `getLatestVersion(deviceId)`

**What it does:**
Returns the highest version number registered for a device (read-only).

**Example:**
```
Input: deviceId="DEVICE-001"
Output: 3

This means versions 1, 2, and 3 are registered, and 3 is the latest.
```

**Why it's useful:**
- Quick check of current latest version
- Helps prevent rollback attempts
- No gas cost (read-only function)

---

## Security Features

### 1. Anti-Rollback Protection

**Problem it solves:**
Attackers might try to downgrade devices to older, vulnerable firmware versions.

**How it works:**
- Contract tracks the latest version for each device
- When verifying, it checks if requested version < latest version
- If yes, it blocks the verification and emits `RollbackAttempted` event

**Example:**
```
Timeline:
1. Register firmware v1 (latest = 1)
2. Register firmware v2 (latest = 2)
3. Register firmware v3 (latest = 3)

Attack attempt:
- Attacker tries to verify v1 (old version)
- Contract sees: v1 < latest (3)
- Result: BLOCKED - RollbackAttempted event emitted
```

### 2. Hash Verification

**Problem it solves:**
Firmware might be tampered with or corrupted.

**How it works:**
- When registering, the firmware hash is stored
- When verifying, the provided hash is compared to stored hash
- If they don't match, verification fails

**Example:**
```
Registered: abc123def456...
Provided:   xyz789ghi012... (different!)
Result: Verification failed - firmware may be tampered
```

### 3. Immutability

**Problem it solves:**
Once data is on blockchain, it cannot be changed or deleted.

**How it works:**
- Blockchain is immutable (cannot be modified)
- All registrations are permanent
- All verification attempts are recorded
- Creates permanent audit trail

### 4. Public Audit Trail

**Problem it solves:**
Need to track who did what and when for security auditing.

**How it works:**
- All operations emit events
- Events are stored permanently on blockchain
- Anyone can query events to see full history
- Includes timestamps and addresses

---

## Gas Costs

**What is gas?**
- Gas is the "fuel" for blockchain operations
- You pay gas fees in ETH
- More complex operations cost more gas

**Estimated costs (Sepolia testnet):**
- `registerFirmware`: ~150,000 - 200,000 gas (~$0.01 - $0.05 on mainnet)
- `verifyFirmware`: ~150,000 - 200,000 gas (~$0.01 - $0.05 on mainnet)
- `getFirmwareInfo`: 0 gas (read-only, free)
- `getLatestVersion`: 0 gas (read-only, free)

**Note:** On Sepolia testnet, gas is free (you use free testnet ETH).

---

## Common Questions

### Q: Can I delete or modify registered firmware?
**A:** No. Once registered, it's permanent. This is by design for security.

### Q: What happens if I register the same version twice?
**A:** The contract will reject it with an error: "This version already exists for this device"

### Q: Can I register version 5 if version 3 is missing?
**A:** Yes! You can skip versions. The contract only checks that new version > current latest.

### Q: Who can register firmware?
**A:** Anyone who can send a transaction (has ETH for gas). In production, you'd add access control.

### Q: Is the firmware binary stored on blockchain?
**A:** No! Only the hash (fingerprint) is stored. The actual firmware file stays off-chain.

### Q: What if I lose my private key?
**A:** You won't be able to send transactions, but all registered data remains on blockchain.

---

## Summary

This contract provides:
1. **Storage**: Store firmware hashes for multiple devices and versions
2. **Verification**: Check if firmware matches registered hash
3. **Anti-Rollback**: Automatically block downgrade attempts
4. **Audit Trail**: Record all operations in events
5. **Transparency**: All data is public and verifiable

It's a simple but powerful system for firmware integrity verification!
