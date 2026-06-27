import sqlite3
import os
import json
import datetime
import json
from cryptography.fernet import Fernet
from blockchain import Blockchain  

class IdentityDatabase:
    def __init__(self, db_name="identity_data.db"):
        self.db_name = db_name
        self.conn = sqlite3.connect(self.db_name, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.create_table()
        self.key = self.load_or_generate_key()
        self.blockchain = Blockchain()

    def create_table(self):
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS identities (
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                user_id TEXT UNIQUE,
                                encrypted_private_key BLOB,
                                dob TEXT,
                                last_login TEXT
                              )''')
        self.conn.commit()

    def load_or_generate_key(self):
        key_file = "secret.key"
        if os.path.exists(key_file):
            with open(key_file, "rb") as kf:
                return kf.read()
        else:
            key = Fernet.generate_key()
            with open(key_file, "wb") as kf:
                kf.write(key)
            return key
        
    def get_public_key(self, user_id):
        self.cursor.execute("SELECT encrypted_private_key FROM identities WHERE user_id = ?", (user_id,))
        result  = self.cursor.fetchone()
        if result:
            return self.decrypt_data(result[0])
        return None    

    def encrypt_data(self, data):
        cipher = Fernet(self.key)
        return cipher.encrypt(data.encode())

    def decrypt_data(self, encrypted_data):
        cipher = Fernet(self.key)
        return cipher.decrypt(encrypted_data).decode()

    def store_private_key(self, user_id, private_key, dob):
        encrypted_key = self.encrypt_data(private_key)
        self.cursor.execute("INSERT OR REPLACE INTO identities (user_id, encrypted_private_key, dob) VALUES (?, ?, ?)",
                            (user_id, encrypted_key, dob))
        self.conn.commit()

        
        self.store_identity_in_blockchain(user_id, encrypted_key)

        
        self.export_identities_to_json()

    def retrieve_private_key(self, user_id):
        self.cursor.execute("SELECT encrypted_private_key FROM identities WHERE user_id = ?", (user_id,))
        result = self.cursor.fetchone()
        if result:
            return self.decrypt_data(result[0])
        return None

    def retrieve_dob(self, user_id):
        """ Rikthen datëlindjen për një përdorues të caktuar """
        self.cursor.execute("SELECT dob FROM identities WHERE user_id = ?", (user_id,))
        result = self.cursor.fetchone()
        return result[0] if result else None

    def get_last_login(self, user_id):
        self.cursor.execute("SELECT last_login FROM identities WHERE user_id = ?", (user_id,))
        result = self.cursor.fetchone()
        if result and result[0]:
            try:
               return json.loads(result[0])  
            except json.JSONDecodeError:
               return None  
        return None

    def store_login(self, user_id, latitude, longitude):
        import datetime
        current_time = datetime.datetime.now().isoformat()  
        login_data = json.dumps({"latitude": latitude, "longitude": longitude, "timestamp": current_time})  
        self.cursor.execute("UPDATE identities SET last_login = ? WHERE user_id = ?", (login_data, user_id))
        self.conn.commit()


    def store_identity_in_blockchain(self, user_id, encrypted_key):
        sender = "system"
        recipient = user_id
        data = encrypted_key.decode()

        self.blockchain.add_transaction(sender, recipient, data)
        self.blockchain.mine_block()
        self.blockchain.create_block(self.blockchain.proof_of_work(self.blockchain.last_block["proof"]),
                                     self.blockchain.hash(self.blockchain.last_block))
        print(f" Identiteti {user_id} u shtua në blockchain!")

    def export_identities_to_json(self, filename="identities.json"):
        self.cursor.execute("SELECT user_id, encrypted_private_key, dob FROM identities")
        identities = self.cursor.fetchall()

        decrypted_identities = [
            {"user_id": user_id, "private_key": self.decrypt_data(encrypted_key), "dob": dob}
            for user_id, encrypted_key, dob in identities
        ]

        with open(filename, "w") as json_file:
            json.dump(decrypted_identities, json_file, indent=4)

        print(f" Identitetet u eksportuan në '{filename}'!")


if __name__ == "__main__":
    db = IdentityDatabase()
    
    
    test_user = "user_test"
    test_private_key = "test_secret_key"
    test_dob = "01-01-2000"

    db.store_private_key(test_user, test_private_key, test_dob)
    print(" Rikuperuar:", db.retrieve_private_key(test_user))
    print(" Datëlindja:", db.retrieve_dob(test_user))

    
    db.export_identities_to_json()



