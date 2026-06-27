import hashlib
import json
import time

class Blockchain:
    def __init__(self):
        self.chain = []
        self.pending_transactions = []
        
        
        self.create_block(previous_hash='1', proof=100)
    
    def create_block(self, proof, previous_hash):
        """ Krijon një bllok të ri dhe e shton në blockchain """
        block = {
            'index': len(self.chain) + 1,
            'timestamp': time.time(),
            'transactions': self.pending_transactions[:],  
            'proof': proof,
            'previous_hash': previous_hash
        }

        print(f" Krijimi i bllokut të ri me {len(self.pending_transactions)} transaksione")  

        self.pending_transactions = []  
        self.chain.append(block)
        return block
    
    def add_transaction(self, sender, recipient, data):
        """ Shton një transaksion të ri në blockchain """
        transaction = {
            'sender': sender,
            'recipient': recipient,
            'data': data
        }
        self.pending_transactions.append(transaction)

        print(f" Transaksion i shtuar: {transaction}")  

        return self.last_block['index'] + 1
    
    def mine_block(self):
        """ Minon një bllok të ri vetëm nëse ka transaksione të reja """
        if not self.pending_transactions:
            print(" Nuk ka transaksione për të shtuar në blockchain!")
            return None
        
        last_proof = self.last_block["proof"]
        proof = self.proof_of_work(last_proof)
        previous_hash = self.hash(self.last_block)
        
        new_block = self.create_block(proof, previous_hash)
        print(f" Bllok i ri krijuar: {new_block}")  
        return new_block
    
    def proof_of_work(self, last_proof):
        proof = 0
        while not self.valid_proof(last_proof, proof):
            proof += 1
        return proof
    
    @staticmethod
    def valid_proof(last_proof, proof):
        guess = f'{last_proof}{proof}'.encode()
        guess_hash = hashlib.sha256(guess).hexdigest()
        return guess_hash[:4] == '0000'  
    
    @property
    def last_block(self):
        return self.chain[-1]
    
    @staticmethod
    def hash(block):
        block_string = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

if __name__ == "__main__":
    blockchain = Blockchain()
    print(" Blockchain initialized:", json.dumps(blockchain.chain, indent=4))

