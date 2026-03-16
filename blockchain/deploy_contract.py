from solcx import compile_source
from web3 import Web3

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:7545"))

account = w3.eth.accounts[0]

with open("device_store.sol","r") as file:
    contract_source = file.read()

compiled = compile_source(contract_source)

contract_id, contract_interface = compiled.popitem()

bytecode = contract_interface["bin"]
abi = contract_interface["abi"]

DeviceStore = w3.eth.contract(abi=abi, bytecode=bytecode)

tx_hash = DeviceStore.constructor().transact({"from":account})

tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

print("Contract Address:", tx_receipt.contractAddress)
print("ABI:", abi)