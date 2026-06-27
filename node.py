from flask import Flask, jsonify, request
from blockchain import Blockchain

app = Flask(__name__)

# Inicimi i një instance të blockchain-it
blockchain = Blockchain()

@app.route('/mine', methods=['GET'])
def mine_block():
    last_proof = blockchain.last_block['proof']
    proof = blockchain.proof_of_work(last_proof)
    previous_hash = blockchain.hash(blockchain.last_block)
    block = blockchain.create_block(proof, previous_hash)
    
    response = {
        'message': "✅ Blloku i ri u minua me sukses!",
        'index': block['index'],
        'transactions': block['transactions'],
        'proof': block['proof'],
        'previous_hash': block['previous_hash']
    }
    return jsonify(response), 200

@app.route('/add_transaction', methods=['POST'])
def add_transaction():
    data = request.get_json()
    required_fields = ['sender', 'recipient', 'data']
    
    if not all(field in data for field in required_fields):
        return jsonify({'error': '❌ Fusha të munguara!'}), 400

    # Shto transaksionin në blockchain
    blockchain.add_transaction(data['sender'], data['recipient'], data['data'])

    # Minon një bllok të ri automatikisht
    last_proof = blockchain.last_block['proof']
    proof = blockchain.proof_of_work(last_proof)
    previous_hash = blockchain.hash(blockchain.last_block)
    block = blockchain.create_block(proof, previous_hash)

    return jsonify({
        'message': "✅ Transaksioni u shtua dhe u minua një bllok i ri!",
        'index': block['index'],
        'transactions': block['transactions'],
        'proof': block['proof'],
        'previous_hash': block['previous_hash']
    }), 201

@app.route('/get_chain', methods=['GET'])
def get_chain():
    response = {
        'chain': blockchain.chain,
        'length': len(blockchain.chain)
    }
    return jsonify(response), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

