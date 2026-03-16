from web3 import Web3

ganache_url = "http://127.0.0.1:7545"
web3 = Web3(Web3.HTTPProvider(ganache_url))

contract_address = "0x61e61cE3638cCF64f2bEEE970C0A5E5d5C5921A2"

abi = [
	{
		"inputs": [
			{
				"internalType": "string",
				"name": "_brand",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "_model",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "_workingCondition",
				"type": "string"
			},
			{
				"internalType": "uint256",
				"name": "_physicalScore",
				"type": "uint256"
			},
			{
				"internalType": "uint256",
				"name": "_damageScore",
				"type": "uint256"
			},
			{
				"internalType": "uint256",
				"name": "_refurbishValue",
				"type": "uint256"
			},
			{
				"internalType": "string",
				"name": "_recommendation",
				"type": "string"
			}
		],
		"name": "storeDevice",
		"outputs": [],
		"stateMutability": "nonpayable",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint256",
				"name": "",
				"type": "uint256"
			}
		],
		"name": "devices",
		"outputs": [
			{
				"internalType": "string",
				"name": "brand",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "model",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "workingCondition",
				"type": "string"
			},
			{
				"internalType": "uint256",
				"name": "physicalScore",
				"type": "uint256"
			},
			{
				"internalType": "uint256",
				"name": "damageScore",
				"type": "uint256"
			},
			{
				"internalType": "uint256",
				"name": "refurbishValue",
				"type": "uint256"
			},
			{
				"internalType": "string",
				"name": "recommendation",
				"type": "string"
			},
			{
				"internalType": "uint256",
				"name": "timestamp",
				"type": "uint256"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [],
		"name": "getDeviceCount",
		"outputs": [
			{
				"internalType": "uint256",
				"name": "",
				"type": "uint256"
			}
		],
		"stateMutability": "view",
		"type": "function"
	}
]

contract = web3.eth.contract(address=contract_address, abi=abi)

account = web3.eth.accounts[0]

def store_device(brand, model, condition, physical, damage, value, confidence):

    tx = contract.functions.storeDevice(
        brand,
        model,
        condition,
        int(physical),
        int(damage),
        int(value),
        int(confidence)
    ).transact({'from': account})

    web3.eth.wait_for_transaction_receipt(tx)