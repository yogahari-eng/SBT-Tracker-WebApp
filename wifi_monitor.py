import subprocess
import json
import time
from datetime import datetime

# Map WiFi name → City
wifi_to_city = {
    "BUS_MDU": "Madurai",
    "BUS_DGL": "Dindigul",
    "BUS_KRR": "Karur",
    "BUS_SLM": "Salem"
}

last_wifi = None   # store previous WiFi

def get_connected_wifi():
    try:
        output = subprocess.check_output(
            "netsh wlan show interfaces",
            shell=True
        ).decode(errors="ignore")

        for line in output.split("\n"):
            line = line.strip()

            # Make sure we only get SSID (not BSSID)
            if line.startswith("SSID") and "BSSID" not in line:
                return line.split(":")[1].strip()

    except Exception as e:
        print("Error:", e)

    return None


while True:
    wifi = get_connected_wifi()

    # Only update when WiFi changes
    if wifi != last_wifi:
        last_wifi = wifi

        city = wifi_to_city.get(wifi, "Unknown Location")

        # Add timestamp for UI
        data = {
            "current_stop": city,
            "wifi_name": wifi,
            "last_updated": datetime.now().strftime("%H:%M:%S")
        }

        with open("stops.json", "w") as f:
            json.dump(data, f)

        print("✅ Updated:", city)

    time.sleep(2)