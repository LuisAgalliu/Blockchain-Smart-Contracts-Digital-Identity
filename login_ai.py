import geopy.distance
import datetime
import pytz

class LoginAI:
    def __init__(self):
        self.threshold_distance_km = 100  
        self.time_threshold_hours = 24  

    def is_suspicious_login(self, last_login, current_login):
        """ Kontrollon nese ky login eshte i dyshimte bazuar ne distance dhe kohe. """
        if not last_login:
            return False  
        
        last_coords = (last_login['latitude'], last_login['longitude'])
        current_coords = (current_login['latitude'], current_login['longitude'])
        distance = geopy.distance.distance(last_coords, current_coords).km
        
        last_time = datetime.datetime.fromisoformat(last_login["timestamp"]).replace(tzinfo=pytz.UTC)
        current_time = datetime.datetime.fromisoformat(current_login['timestamp']).replace(tzinfo=pytz.UTC)
        time_diff = (current_time - last_time).total_seconds() / 3600

        print(f" Login i fundit: {last_coords} ({last_login.get('city', 'Unknown')}, {last_login.get('country', 'Unknown')})")
        print(f" Login aktual: {current_coords} ({current_login.get('city', 'Unknown')}, {current_login.get('country', 'Unknown')})")
        print(f" Distanca: {distance} km,  Koha mes login-eve: {time_diff} ore")

        return distance > self.threshold_distance_km and time_diff < self.time_threshold_hours

