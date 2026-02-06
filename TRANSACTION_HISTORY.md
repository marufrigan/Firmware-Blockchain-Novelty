# Contract Transaction History

## Overview

This document contains all transactions performed on the FirmwareRegistry contract deployed at `0x71fCCd1aE66CD4F0723a408D41F50167261BAE03` on Sepolia testnet.

## Contract Deployment

| Property | Value |
|----------|-------|
| **Transaction Hash** | 0xe69dc73115b20eac07d3799a2aa2affd0deae12de0e7339b51b558b42b69b1c4 |
| **Type** | Contract Creation |
| **Block Number** | 10064607 |
| **Status** | Success |
| **Gas Fee** | 0.00236008 SepoliaETH |
| **Time** | 53 minutes ago (2026-01-17) |

## Registration Transactions

| Transaction Hash | Method | Block | Status | Gas Fee (SepoliaETH) | Time |
|------------------|--------|-------|--------|----------------------|------|
| 0x1e73b0a2a2dc9e4a9972e6285adfa3827416dc888418e03b85d1b11bccf3a4ce | registerFirmware | 10064710 | Success | 0.00012354 | 32m ago |
| 0xb25f33276737617f2951c3ab0aecb9587d00224e084c46210722229c88d20f1b | registerFirmware | 10064716 | Success | 0.00010748 | 31m ago |
| 0xebbe3dd65bbab3178b1f5bd43c0f9e334dffe8c047aeebc8181594ad95da7328 | registerFirmware | 10064731 | Success | 0.00012235 | 28m ago |
| 0x1d48d2f9dcee11932b99641b9bd8d2bb08f34625521c465ab8886878e10285ac | registerFirmware | 10064765 | Success | 0.00010199 | 21m ago |

**Average Registration Gas Fee:** 0.00011359 SepoliaETH

## Verification Transactions

| Transaction Hash | Method | Block | Status | Gas Fee (SepoliaETH) | Time |
|------------------|--------|-------|--------|----------------------|------|
| 0x9f8c3bb4ff315b67f04fa7d4637d38296c2b8a057faccfe70968502cb38a7b34 | verifyFirmwareTx | 10064713 | Success | 0.00003749 | 32m ago |
| 0x4e48e138a2a6c283b59f90b7250029b5bdf5cef344d6494c4936d2d27a078c17 | verifyFirmwareTx | 10064718 | Success | 0.00003973 | 31m ago |
| 0x48e138a2a6c283b59f90b7250029b5bdf5cef344d6494c4936d2d27a078c17 | verifyFirmwareTx | 10064762 | Success | 0.00003978 | 22m ago |
| 0xeeae6072d2f513bd540e61e8d60b3a5b203d60b57a07cbaf703d7e4de24fe82f | verifyFirmwareTx | 10064766 | Success | 0.00003942 | 21m ago |
| 0x87de0313366888c1e33cb46d5ec7f10e933fe420daa8bdf6250c1a4e3b5f689b | verifyFirmwareTx | 10064767 | Success | 0.00003598 | 21m ago |

**Average Verification Gas Fee:** 0.00003848 SepoliaETH

## Failed Transactions

| Transaction Hash | Method | Block | Status | Gas Fee (SepoliaETH) | Time | Notes |
|------------------|--------|-------|--------|----------------------|------|-------|
| 0x3f44598226ebb2d90e7b0cbb10e2c33055cf56af8883069e2e7607e6251f3c23 | 0xc7e3e73d | 10064693 | Failed | 0.00002548 | 36m ago | Initial test with incorrect ABI |

## Gas Cost Analysis

| Operation Type | Count | Total Gas Fee | Average Gas Fee | Min Gas Fee | Max Gas Fee |
|----------------|-------|---------------|-----------------|-------------|-------------|
| **Contract Deployment** | 1 | 0.00236008 | 0.00236008 | 0.00236008 | 0.00236008 |
| **Registration** | 4 | 0.00045436 | 0.00011359 | 0.00010199 | 0.00012354 |
| **Verification** | 5 | 0.00019240 | 0.00003848 | 0.00003598 | 0.00003978 |
| **Failed** | 1 | 0.00002548 | 0.00002548 | 0.00002548 | 0.00002548 |
| **Total** | 11 | 0.00303232 | 0.00027567 | - | - |

## Transaction Summary

- **Total Transactions:** 11
- **Successful Transactions:** 10
- **Failed Transactions:** 1
- **Total Gas Fees Paid:** 0.00303232 SepoliaETH
- **Registration Operations:** 4
- **Verification Operations:** 5
- **Contract Creation:** 1

## Observations

1. **Registration costs more than verification** - Registration requires ~3x more gas than verification
2. **Consistent gas costs** - Verification operations have very consistent gas costs (0.00003598 - 0.00003978)
3. **Registration variation** - Registration costs vary slightly (0.00010199 - 0.00012354) depending on data size
4. **Failed transaction** - One failed transaction occurred during initial testing with incorrect contract ABI

## Etherscan Links

- **Contract Address:** https://sepolia.etherscan.io/address/0x71fCCd1aE66CD4F0723a408D41F50167261BAE03
- **All Transactions:** https://sepolia.etherscan.io/address/0x71fCCd1aE66CD4F0723a408D41F50167261BAE03#internaltx

## Notes

- All gas fees are in Sepolia testnet ETH (not mainnet ETH)
- Gas fees on testnet are significantly lower than mainnet
- These costs are for demonstration purposes on testnet
- Actual mainnet costs would be higher and depend on current gas prices
