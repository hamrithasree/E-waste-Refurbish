from web3 import Web3
import json

# Connect to Ganache
ganache_url = "http://127.0.0.1:7545"
web3 = Web3(Web3.HTTPProvider(ganache_url))

# Check connection
if not web3.is_connected():
    raise Exception("Blockchain not connected")

# Ganache account
account = web3.eth.accounts[0]

# Contract address (copy from Remix after deployment)
contract_address = "0xcD6a42782d230D7c13A74ddec5dD140e55499Df9"

# Load ABI
with open("blockchain/DeviceStoreABI.json") as f:
    abi = json.load(f)

contract = web3.eth.contract(address=contract_address, abi=abi)


def store_device_data(
        brand,
        model,
        working_condition,
        physical_score,
        damage_score,
        refurbish_value,
        recommendation
):

    tx = contract.functions.storeDevice(
        brand,
        model,
        working_condition,
        int(physical_score),
        int(damage_score),
        int(refurbish_value),
        recommendation
    ).transact({
        'from': account
    })

    receipt = web3.eth.wait_for_transaction_receipt(tx)

    return receipt.transactionHash.hex()