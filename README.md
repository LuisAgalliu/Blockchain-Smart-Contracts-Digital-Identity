# Blockchain Smart Contracts Digital Identity

Blockchain Smart Contracts Digital Identity is a Python-based prototype for managing digital identities using blockchain concepts, smart-contract-style validation, encryption, SQLite storage, and a simple graphical interface.

The project demonstrates how a digital identity can be created, encrypted, stored locally, and registered as a transaction inside a basic blockchain structure. It also includes a small Flask API for blockchain operations and a Tkinter desktop interface for interacting with the identity system.

## Project Overview

The purpose of this project is to explore the use of blockchain and smart contract logic for digital identity management. Each identity is represented with user data and a public/private key value, while the system generates a hash-based contract to validate the integrity of the identity data.

The project is intended for academic and learning purposes, especially for understanding:

- Basic blockchain structure
- Proof-of-work mechanism
- Transaction creation and block mining
- Smart contract style validation
- Digital identity registration
- Data encryption with Fernet
- Local data storage with SQLite
- Desktop GUI development with Tkinter
- REST API development with Flask

## Main Features

- Create digital identities through a graphical interface
- Store encrypted identity keys in a local SQLite database
- Generate identity smart contracts with SHA-256 hashing
- Validate identity contracts using hash comparison
- Add identity data as blockchain transactions
- Mine new blocks using a simple proof-of-work algorithm
- Export identity data to JSON
- Access blockchain functions through Flask API endpoints

## Technologies Used

- Python
- Tkinter
- Flask
- SQLite
- Cryptography / Fernet
- SHA-256 hashing
- JSON
- Basic blockchain logic

## Project Structure

```text
BlockSmartProject/
├── blockchain.py          # Core blockchain logic, blocks, transactions and proof of work
├── smart_contracts.py     # Smart contract style identity creation and validation
├── database.py            # SQLite database and encryption logic
├── gui.py                 # Tkinter graphical user interface
├── node.py                # Flask API for blockchain endpoints
├── decrypt.py             # Utility script for decrypting encrypted data
├── identity_data.py       # Additional identity data module
├── README.md              # Project documentation
└── .gitignore             # Files excluded from GitHub
```

## How It Works

1. The user creates a digital identity through the Tkinter interface.
2. The identity data is processed by the smart contract module.
3. A SHA-256 hash is generated for the identity contract.
4. The key data is encrypted using Fernet encryption.
5. The encrypted data is stored in SQLite.
6. The identity registration is added as a blockchain transaction.
7. A new block is mined and added to the blockchain.

## Running the Desktop Application

Install the required dependencies:

```bash
pip install flask cryptography
```

Run the GUI application:

```bash
python gui.py
```

This opens the desktop interface where a user can create and view digital identities.

## Running the Flask Blockchain Node

Start the Flask API server:

```bash
python node.py
```

The server runs by default at:

```text
http://localhost:5000
```

Available API endpoints:

```text
GET  /mine
POST /add_transaction
GET  /get_chain
```

Example transaction body for `/add_transaction`:

```json
{
  "sender": "system",
  "recipient": "user123",
  "data": "identity data"
}
```

## Security Note

This project may generate local files such as:

```text
secret.key
identity_data.db
identities.json
```

These files can contain sensitive or private information and should not be uploaded to GitHub. They are excluded in the provided `.gitignore` file.

Before publishing this project, make sure that the following files are not included in the repository:

```text
secret.key
identity_data.db
identities.json
.env
```

## Important Disclaimer

This is an educational prototype and should not be used as a real production identity system. A production blockchain identity platform would require stronger cryptographic design, secure key management, access control, distributed consensus, auditing, and compliance with privacy regulations.

## Future Improvements

- Add user authentication
- Improve smart contract simulation
- Add persistent blockchain storage
- Create a better dashboard for identities and blocks
- Add role-based access control
- Improve validation and error handling
- Add unit tests
- Add API documentation
- Replace local key storage with a safer key management approach

## Author

Developed by Luis Agalliu as part of a practical project exploring blockchain, smart contracts, encryption, and digital identity management with Python.
