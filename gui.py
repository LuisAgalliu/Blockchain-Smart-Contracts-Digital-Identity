import tkinter as tk
from tkinter import messagebox
import requests
from smart_contracts import SmartContract
from database import IdentityDatabase

class IdentityApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Identiteti Digjital")
        self.root.geometry("500x400")
        self.root.configure(bg="#2c3e50")

        self.contract_system = SmartContract(contract_owner="Admin")
        self.db = IdentityDatabase()

        self.create_widgets()
    
    def create_widgets(self):
        tk.Label(self.root, text="Menaxhimi i Identitetit", font=("Arial", 18, "bold"), bg="#2c3e50", fg="white").pack(pady=10)

        tk.Label(self.root, text="User ID:", bg="#2c3e50", fg="white").pack()
        self.user_id_entry = tk.Entry(self.root, width=30)
        self.user_id_entry.pack(pady=5)

        tk.Label(self.root, text="Celsi:", bg="#2c3e50", fg="white").pack()
        self.public_key_entry = tk.Entry(self.root, width=30)
        self.public_key_entry.pack(pady=5)

        tk.Label(self.root, text="Emri:", bg="#2c3e50", fg="white").pack()
        self.name_entry = tk.Entry(self.root, width=30)
        self.name_entry.pack(pady=5)

        tk.Label(self.root, text="Datelindja (YYYY-MM-DD):", bg="#2c3e50", fg="white").pack()
        self.dob_entry = tk.Entry(self.root, width=30)
        self.dob_entry.pack(pady=5)

        tk.Button(self.root, text="Krijo Identitet", command=self.create_identity, bg="#1abc9c", fg="white").pack(pady=10)
        tk.Button(self.root, text="Shiko Identitetin", command=self.show_identities, bg="#3498db", fg="white").pack(pady=5)

    def create_identity(self):
        user_id = self.user_id_entry.get()
        public_key = self.public_key_entry.get()
        name = self.name_entry.get()
        dob = self.dob_entry.get()

        if not user_id or not public_key or not name or not dob:
            messagebox.showerror("Error", "Te gjitha fushat duhen plotesuar!")
            return

        identity_contract = self.contract_system.create_identity_contract(
            user_id=user_id,
            public_key=public_key,
            personal_data={"name": name, "dob": dob}
        )

        self.db.store_private_key(user_id, public_key, dob)
        self.db.export_identities_to_json()

        self.add_to_blockchain(user_id, public_key, name, dob)

    def add_to_blockchain(self, user_id, public_key, name, dob):
        data = {
            "sender": "System",  
            "recipient": user_id,
            "data": f"{public_key}, {name}, {dob}"
        }

        try:
            response = requests.post("http://192.168.123.173:5000/add_transaction", json=data)
            if response.status_code == 201:
                messagebox.showinfo("Sukses", "Te dhenat u shtuan me sukses në blockchain!")
            else:
                messagebox.showerror("Gabim", f"Deshtoi: {response.text}")
        except Exception as e:
            messagebox.showerror("Gabim", f"Nuk mund te lidhem me serverin: {str(e)}")

    def show_identities(self):
        identities = self.contract_system.get_contracts()
        identity_text = "\n".join([f"User: {c['user_id']}, Name: {c['personal_data']['name']}" for c in identities])

        if not identity_text:
            identity_text = "Asnje identitet nuk u gjete!"

        messagebox.showinfo("Identitetet u ruajten", identity_text)

if __name__ == "__main__":
    root = tk.Tk()
    app = IdentityApp(root)
    root.mainloop()



