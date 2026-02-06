# Evaluation Data - Gas Costs and Latency

## Gas Cost Analysis

### Contract Deployment
- **Transaction Hash**: 0xe69dc73115b20eac07d3799a2aa2affd0deae12de0e7339b51b558b42b69b1c4
- **Gas Used**: 913,425 gas
- **Gas Price**: 2.58 Gwei
- **Total Cost**: 0.00236008 SepoliaETH
- **Block Number**: 10064607

### Registration Operations

| Transaction Hash | Gas Used | Cost (SepoliaETH) | Block |
|------------------|----------|-------------------|-------|
| 0x1e73b0a2a2dc9e4a99... | 115,428 | 0.00012354 | 10064710 |
| 0xb25f33276737617f29... | 98,328 | 0.00010748 | 10064716 |
| 0xebbe3dd65bbab3178b... | 115,428 | 0.00012235 | 10064731 |
| 0x1d48d2f9dcee11932b... | 98,328 | 0.00010199 | 10064765 |

**Registration Statistics:**
- Average Gas: 106,878 gas
- Minimum Gas: 98,328 gas
- Maximum Gas: 115,428 gas
- Average Cost: 0.00011384 SepoliaETH

### Verification Operations

| Transaction Hash | Gas Used | Cost (SepoliaETH) | Block |
|------------------|----------|-------------------|-------|
| 0x9f8c3bb4ff315b67f0... | 35,640 | 0.00003749 | 10064713 |
| 0x4e48e138a2a6c283b5... | 38,463 | 0.00003973 | 10064718 |
| 0xeeae6072d2f513bd54... | 38,463 | 0.00003942 | 10064766 |
| 0x87de0313366888c1e3... | 35,640 | 0.00003598 | 10064767 |

**Verification Statistics:**
- Average Gas: 37,052 gas
- Minimum Gas: 35,640 gas
- Maximum Gas: 38,463 gas
- Average Cost: 0.00003816 SepoliaETH

## Latency Analysis

**Note:** Latency is calculated as the time difference between consecutive block timestamps. Actual transaction confirmation time may vary.


- **Average Latency**: 97.71 seconds
- **Minimum Latency**: 12 seconds
- **Maximum Latency**: 408 seconds
- **Number of Measurements**: 7

### Latency Breakdown
- Measurement 1: 36 seconds
- Measurement 2: 36 seconds
- Measurement 3: 24 seconds
- Measurement 4: 156 seconds
- Measurement 5: 408 seconds
- Measurement 6: 12 seconds
- Measurement 7: 12 seconds

## Anti-Rollback Proof

**Rollback Attempt Transaction:**
- **Transaction Hash**: 0xeeae6072d2f513bd540e61e8d60b3a5b203d60b57a07cbaf703d7e4de24fe82f
- **Status**: Success
- **Gas Used**: 38,463 gas (if rollback_data else 'N/A')
- **Block Number**: 10064766
- **Etherscan Link**: https://sepolia.etherscan.io/tx/0xeeae6072d2f513bd540e61e8d60b3a5b203d60b57a07cbaf703d7e4de24fe82f

**Note:** This transaction shows a rollback attempt was detected and blocked by the smart contract. The transaction succeeded (status: Success) but the verification returned false and emitted a RollbackAttempted event.

## Summary Table

| Operation Type | Average Gas | Min Gas | Max Gas | Average Cost (SepoliaETH) |
|----------------|-------------|---------|---------|---------------------------|
| Deployment | 913,425 | 913,425 | 913,425 | 0.00236008 |
| Registration | 106,878 | 98,328 | 115,428 | 0.00011384 |
| Verification | 37,052 | 35,640 | 38,463 | 0.00003816 |

## Notes

- All costs are in Sepolia testnet ETH (not mainnet)
- Gas prices on testnet are typically lower than mainnet
- Actual mainnet costs would be higher and depend on current gas prices
- Latency measurements are based on block timestamps
- All transactions are publicly verifiable on Etherscan
