import os
from dotenv import load_dotenv
from web3 import Web3

load_dotenv()

rpc_url = os.getenv("SEPOLIA_RPC_URL")

if not rpc_url:
    print("ERROR: SEPOLIA_RPC_URL not found in .env")
    print("Fix: open .env and add SEPOLIA_RPC_URL=https://sepolia.infura.io/v3/YOUR_KEY")
    raise SystemExit(1)

w3 = Web3(Web3.HTTPProvider(rpc_url))

print("Connected:", w3.is_connected())

if w3.is_connected():
    print("Chain ID:", w3.eth.chain_id)
else:
    print("Connection failed. Check your Infura key and SEPOLIA_RPC_URL.")
