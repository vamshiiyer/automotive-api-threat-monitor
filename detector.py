import pandas as pd
import math
import logging

# Setup Logging
logging.basicConfig(
    filename='security_alerts.log',
    level=logging.WARNING,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Mock Database of Vehicle Owners (Digital Twin Metadata)
VEHICLE_OWNERS = {
    "CAR_001": "USER_789",
    "CAR_002": "USER_456"
}

def haversine_distance(lat1, lon1, lat2, lon2):
    R = 3958.8
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (math.sin(dlat / 2)**2 + 
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def run_anomaly_detection(file_path):
    df = pd.read_csv(file_path)
    print(f"--- 🛡️ Connected Car Security Monitor Active ---\n")
    
    for i in range(1, len(df)):
        curr = df.iloc[i]
        prev = df.iloc[i-1]
        
        # --- CHECK 1: Authorization (BOLA/IDOR Prevention) ---
        authorized_owner = VEHICLE_OWNERS.get(curr['vin'])
        
        if curr['user_id'] != authorized_owner:
            alert = f"🛑 [BOLA ALERT] Unauthorized access attempt on {curr['vin']} by {curr['user_id']}!"
            print(alert)
            logging.error(alert)
            continue # Skip the rest of the checks for this malicious packet
        
        # --- CHECK 2: Operational Context (Physics Check) ---
        dist = haversine_distance(prev['lat'], prev['lon'], curr['lat'], curr['lon'])
        actual_speed = dist / (1/60) # 1 minute interval
        
        if actual_speed > 150:
            alert = f"⚠️ [SPOOF ALERT] Impossible movement for {curr['vin']}: {actual_speed:.2f} mph."
            print(alert)
            logging.warning(alert)
        else:
            print(f"✅ [SECURE] Packet {i} verified for {curr['vin']}.")

if __name__ == "__main__":
    run_anomaly_detection('telematics_logs.csv')