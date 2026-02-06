# Quick Start Guide

Follow these steps to get started quickly.

## 1. Install Dependencies

```bash
pip3 install -r requirements.txt
```

## 2. Setup .env File

Create `.env` in the project root:

```env
SEPOLIA_RPC_URL=https://sepolia.infura.io/v3/YOUR_INFURA_KEY
ACCOUNT_ADDRESS=0xYourMetaMaskAddress
PRIVATE_KEY=0xYourPrivateKey
CONTRACT_ADDRESS=0x...  # Add after deploying contract
```

## 3. Get Testnet ETH

Visit https://sepoliafaucet.com/ and get free Sepolia ETH.

## 4. Deploy Contract

1. Go to https://remix.ethereum.org/
2. Create new file: `FirmwareRegistry.sol`
3. Copy contents from `Contracts/FirmwareRegistry.sol`
4. Compile (Solidity 0.8.20+)
5. Deploy to Sepolia (Injected Provider - MetaMask)
6. Copy contract address to `.env`

## 5. Test the System

```bash
# Compute hash
cd python
python3 compute_hash.py ../firmware/device_firmware_v1.bin

# Register firmware (use hash from above)
python3 register_firmware.py "DEVICE-001" 1 "paste_hash_here"

# Verify firmware
python3 verify_firmware.py "DEVICE-001" 1 "paste_hash_here"
```

## 6. Test Anti-Rollback

```bash
# Register v2
python3 compute_hash.py ../firmware/device_firmware_v2.bin
python3 register_firmware.py "DEVICE-001" 2 "hash_v2"

# Try to verify v1 (should be blocked)
python3 verify_firmware.py "DEVICE-001" 1 "hash_v1"
```

## Full Documentation

See `README.md` for complete instructions and `CONTRACT_EXPLANATION.md` for contract details.
