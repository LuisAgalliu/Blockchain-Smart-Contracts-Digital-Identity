from cryptography.fernet import Fernet

# Lexo çelesin sekret nga `secret.key`
with open("secret.key", "rb") as key_file:
    secret_key = key_file.read()

# Krijo objektin për dekriptim
cipher = Fernet(secret_key)

# Vendos ketu kodin e enkriptuar që do të dekriptohet
encrypted_data = "gAAAAABn7SMlApLPDS5akp4xw0LjHCNOG0JXWghmVwjeMJxZz8Q4WLLQWbsWb6jhD82EcehwAgWKibYzLaMweyujJMXOLbRZzA=="

# Dekripto te dhenat
decrypted_data = cipher.decrypt(encrypted_data.encode()).decode()

# Shfaq rezultatin
print("Të dhënat e dekriptuara:", decrypted_data)
