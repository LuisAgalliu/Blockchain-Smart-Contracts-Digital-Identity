import json
import hashlib

class SmartContract:
    def __init__(self, contract_owner):
        self.contract_owner = contract_owner
        self.contracts = []
    
    def create_identity_contract(self, user_id, public_key, personal_data):
        contract = {
            'user_id': user_id,
            'public_key': public_key,
            'personal_data': personal_data,
            'contract_hash': self.generate_contract_hash(user_id, public_key, personal_data)
        }
        
        self.contracts.append(contract)
        return contract
    
    @staticmethod
    def generate_contract_hash(user_id, public_key, personal_data):
        contract_string = f"{user_id}{public_key}{json.dumps(personal_data, sort_keys=True)}"
        return hashlib.sha256(contract_string.encode()).hexdigest()
    
    def validate_contract(self, contract):
        expected_hash = self.generate_contract_hash(contract['user_id'], contract['public_key'], contract['personal_data'])
        return expected_hash == contract['contract_hash']
    
    def get_contracts(self):
        return self.contracts

if __name__ == "__main__":
    contract_system = SmartContract(contract_owner="Admin")
    
    
    identity_contract = contract_system.create_identity_contract(
        user_id="user123",
        public_key="abcdef123456",
        personal_data={"name": "John Doe", "dob": "1990-01-01", "national_id": "123456789"}
    )
    
    print("Identity Smart Contract Created:", json.dumps(identity_contract, indent=4))
    print("Contract Validation:", contract_system.validate_contract(identity_contract))