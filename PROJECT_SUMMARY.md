# Project Summary - Firmware Blockchain Integrity Verification System

## Project Overview
A blockchain-based firmware integrity verification system with anti-rollback protection, implemented as a research prototype.

## What's Included

### Smart Contract
- **File**: `Contracts/FirmwareRegistry.sol`
- **Deployed Address**: 0x71fCCd1aE66CD4F0723a408D41F50167261BAE03
- **Network**: Sepolia Testnet
- **Features**: Device ID support, firmware versioning, anti-rollback protection, audit events

### Python Scripts
- `python/compute_hash.py` - Computes SHA-256 hash of firmware files
- `python/register_firmware.py` - Registers firmware on blockchain
- `python/verify_firmware.py` - Verifies firmware integrity
- `python/test_connection.py` - Tests blockchain connection

### Documentation
- `README.md` - Complete setup and usage guide
- `CONTRACT_EXPLANATION.md` - Detailed contract explanation
- `USAGE_GUIDE.md` - Usage examples and scenarios
- `QUICK_START.md` - Quick reference guide
- `DEPLOYMENT_INFO.md` - Deployment details
- `CONTRACT_ABI.json` - Contract ABI for integration

### Configuration
- `.env` - Environment variables (RPC URL, account, contract address)
- `requirements.txt` - Python dependencies

### Sample Files
- `firmware/device_firmware_v1.bin` - Sample firmware v1
- `firmware/device_firmware_v2.bin` - Sample firmware v2
- `firmware/device_firmware_v1_tampered.bin` - Test file for tampering detection

## Key Features Implemented
1. Firmware versioning (multiple versions per device)
2. Device ID support (unique device identification)
3. Anti-rollback protection (blocks downgrade attempts)
4. On-chain audit events (all operations logged)
5. Software-only solution (no hardware/TPM/ZK required)

## Testing Status
- Registration tested and working
- Verification tested and working
- Rollback protection tested and working
- Multiple devices tested
- All features verified on Sepolia testnet

## Important Links
- Contract on Etherscan: https://sepolia.etherscan.io/address/0x71fCCd1aE66CD4F0723a408D41F50167261BAE03
- Account on Etherscan: https://sepolia.etherscan.io/address/0x7B9BcD6a8088DD90bD7b4470E55c38D451F541B1

## For Your Paper
All code, documentation, and deployment information is saved locally in this directory.
The contract is permanently deployed on Sepolia testnet and can be referenced by its address.
All transactions are publicly verifiable on Etherscan.

