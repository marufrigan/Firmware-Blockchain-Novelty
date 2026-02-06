# Contract Deployment Information

## Contract Details
- **Contract Name**: FirmwareRegistry
- **Contract Address**: 0x71fCCd1aE66CD4F0723a408D41F50167261BAE03
- **Network**: Sepolia Testnet (Chain ID: 11155111)
- **Compiler Version**: Solidity 0.8.20
- **Deployment Date**: January 2025

## Deployment Account
- **Account Address**: 0x7B9BcD6a8088DD90bD7b4470E55c38D451F541B1
- **Network**: Sepolia Testnet

## Contract Source Code
- **Location**: `Contracts/FirmwareRegistry.sol`
- **ABI**: `CONTRACT_ABI.json`

## Verification
Contract is verified and can be viewed on Etherscan:
https://sepolia.etherscan.io/address/0x71fCCd1aE66CD4F0723a408D41F50167261BAE03

## Key Functions
- `registerFirmware(bytes32 deviceId, uint256 version, bytes32 firmwareHash)`
- `verifyFirmwareTx(bytes32 deviceId, uint256 version, bytes32 firmwareHash)`
- `verifyFirmwareView(bytes32 deviceId, uint256 version, bytes32 firmwareHash)`
- `getFirmwareInfo(bytes32 deviceId, uint256 version)`
- `getLatestVersion(bytes32 deviceId)`
- `deviceIdFromString(string deviceIdString)`

## Events
- `FirmwareRegistered(bytes32 indexed deviceId, uint256 indexed version, bytes32 firmwareHash, address indexed registeredBy, uint256 timestamp)`
- `FirmwareVerified(bytes32 indexed deviceId, uint256 indexed version, bytes32 firmwareHash, bool isValid, bool rollbackBlocked, address indexed verifiedBy, uint256 timestamp)`
- `RollbackAttempted(bytes32 indexed deviceId, uint256 attemptedVersion, uint256 currentLatestVersion, address indexed attemptedBy, uint256 timestamp)`

## Important Notes
- Contract is deployed on Sepolia testnet (not mainnet)
- Contract address is saved in `.env` file as `CONTRACT_ADDRESS`
- All transactions are publicly viewable on Etherscan
- Contract code is immutable once deployed

