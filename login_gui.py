import tkinter as tk
from tkinter import messagebox, simpledialog
import requests
from database import IdentityDatabase
from login_ai import LoginAI

class LoginApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Login - Identiteti Dixhital")
        self.root.geometry("400x300")
        self.root.configure(bg="#2c3e50")  # Ngjyra e sfondit
        
        self.db = IdentityDatabase()
        self.ai = LoginAI()
        
        self.create_widgets()
    
    def create_widgets(self):
        tk.Label(self.root, text="User ID:", bg="#2c3e50", fg="white").pack()
        self.user_id_entry = tk.Entry(self.root, width=30)
        self.user_id_entry.pack(pady=5)

        tk.Label(self.root, text="Çelsi :", bg="#2c3e50", fg="white").pack()
        self.public_key_entry = tk.Entry(self.root, width=30, show="●")  # Fsheh Çelësin Publik
        self.public_key_entry.pack(pady=5)
        
        tk.Button(self.root, text="Login", command=self.login, bg="#1abc9c", fg="white").pack(pady=20)
    
    def get_current_location(self):
        try:
            response = requests.get("http://ip-api.com/json/")
            data = response.json()
            return data["lat"], data["lon"], data["query"]
        except:
            return None, None, None
    
    def login(self):
        user_id = self.user_id_entry.get()
        public_key = self.public_key_entry.get()
        
        if not user_id or not public_key:
            messagebox.showerror("Gabim", "Plotesoni te gjitha fushat!")
            return
        
        stored_key = self.db.retrieve_private_key(user_id)
        if stored_key != public_key:
            messagebox.showerror("Gabim", "User ID ose Çelësi Publik gabim!")
            return
        
        latitude, longitude, ip_address = self.get_current_location()
        last_login = self.db.get_last_login(user_id)
        current_login = {"latitude": latitude, "longitude": longitude, "timestamp": "2025-03-28T12:00:00"}
        
        if self.ai.is_suspicious_login(last_login, current_login):
            self.verify_birthdate(user_id)
        else:
            self.db.store_login(user_id, latitude, longitude)
            messagebox.showinfo("Sukses", "Hyrja u krye me sukses!")
    
    def verify_birthdate(self, user_id):
        dob = self.db.retrieve_dob(user_id)
        if not dob:
            messagebox.showerror("Gabim", "Datelindja nuk u gjet per kete perdorues!")
            return
        
        dob_window = tk.Toplevel(self.root)
        dob_window.title("Verifikim Datelindjeje")
        dob_window.geometry("300x150")
        dob_window.configure(bg="#2c3e50")  
        
        tk.Label(dob_window, text="Vendosni Datelindjen:", bg="#2c3e50", fg="white").pack()
        dob_entry = tk.Entry(dob_window, width=20)
        dob_entry.pack(pady=5)
        
        def check_dob():
            if dob_entry.get() == dob:
                self.db.store_login(user_id, *self.get_current_location()[:2])
                messagebox.showinfo("Sukses", "Hyrja u verifikua!")
                dob_window.destroy()
            else:
                messagebox.showerror("Gabim", "Datelindja nuk përputhet!")
        
        tk.Button(dob_window, text="Verifiko", command=check_dob, bg="#1abc9c", fg="white").pack(pady=10)

if __name__ == "__main__":
    root = tk.Tk()
    app = LoginApp(root)
    root.mainloop()



