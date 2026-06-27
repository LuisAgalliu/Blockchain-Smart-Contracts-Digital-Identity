from flask import Flask, request, jsonify
from database import IdentityDatabase
from login_ai import LoginAI
import datetime
import requests

app = Flask(__name__)
db = IdentityDatabase()
ai = LoginAI()

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    user_id = data.get('user_id')
    public_key = data.get('public_key')
    
    print(f"🔹 Kërkesë për login nga përdoruesi: {user_id}")
    print(f"🔹 Çelësi Publik i marrë: {public_key}")
    
    
    stored_key = db.get_public_key(user_id)
    if not stored_key or stored_key != public_key:
        print(" Kredencialet janë të pasakta!")
        return jsonify({'error': 'Invalid credentials'}), 401
    
    
    ip_address = request.headers.get('X-Forwarded-For', request.remote_addr)
    print(f" IP e përdoruesit: {ip_address}")
    
    
    location_data = get_location(ip_address)
    print(f" Vendndodhja e përcaktuar: {location_data}")
    
    
    last_login = db.get_last_login(user_id)
    current_login = {
        'latitude': location_data['latitude'],
        'longitude': location_data['longitude'],
        'timestamp': datetime.datetime.utcnow().isoformat()
    }
    
    print(f" Login-i i fundit: {last_login}")
    print(f" Login-i aktual: {current_login}")
    
    
    if location_data['latitude'] == 41.3275 and location_data['longitude'] == 19.8189:
        print(" IP e përdoruesit është nga Tirana. Login i lejuar.")
        db.store_login(user_id, current_login)
        return jsonify({'message': 'Login successful'})
    
    
    if ai.is_suspicious_login(last_login, current_login):
        print("⚠️ Ky login është i dyshimtë! Kërkohet datëlindja për verifikim.")
        return jsonify({'warning': 'Suspicious login detected. Enter your birthdate for verification.'}), 403
    
    
    db.store_login(user_id, current_login)
    print(" Login i suksesshëm!")
    
    return jsonify({'message': 'Login successful'})


def get_location(ip):
    """ Simulimi i një API që merr vendndodhjen nga IP """
    return {'latitude': 41.3275, 'longitude': 19.8189}  

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)



