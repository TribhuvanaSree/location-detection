# import serial
# import tkinter as tk
# from tkinter import messagebox
# import webbrowser
# import time

# # Setup Serial connection (change COM port if needed)
# ser = serial.Serial('COM3', 9600, timeout=1)  # Make sure COM3 is correct
# time.sleep(2)  # Give time for connection

# # Tkinter setup
# root = tk.Tk()
# root.title("GPS Tracker")

# lat_label = tk.Label(root, text="Latitude: Waiting...", font=('Arial', 14))
# lat_label.pack(pady=10)

# lon_label = tk.Label(root, text="Longitude: Waiting...", font=('Arial', 14))
# lon_label.pack(pady=10)

# map_button = tk.Button(root, text="Open in Google Maps", state=tk.DISABLED)
# map_button.pack(pady=20)

# # Store coordinates globally
# current_lat = None
# current_lon = None

# def open_maps():
#     if current_lat and current_lon:
#         url = f"https://www.google.com/maps?q={current_lat},{current_lon}"
#         webbrowser.open(url)

# map_button.config(command=open_maps)

# def update_data():
#     global current_lat, current_lon

#     try:
#         line = ser.readline().decode('utf-8', errors='ignore').strip()

#         if "$GNGGA" in line or "$GPGGA" in line:
#             parts = line.split(',')

#             if len(parts) > 5 and parts[2] and parts[4]:
#                 # Parse Latitude
#                 lat_raw = parts[2]
#                 lat_deg = float(lat_raw[:2])
#                 lat_min = float(lat_raw[2:])
#                 lat = lat_deg + lat_min / 60.0
#                 if parts[3] == 'S':
#                     lat = -lat

#                 # Parse Longitude
#                 lon_raw = parts[4]
#                 lon_deg = float(lon_raw[:3])
#                 lon_min = float(lon_raw[3:])
#                 lon = lon_deg + lon_min / 60.0
#                 if parts[5] == 'W':
#                     lon = -lon

#                 current_lat = round(lat, 6)
#                 current_lon = round(lon, 6)

#                 lat_label.config(text=f"Latitude: {current_lat}")
#                 lon_label.config(text=f"Longitude: {current_lon}")
#                 map_button.config(state=tk.NORMAL)

#                 print(f"Latitude: {current_lat}, Longitude: {current_lon}")
#                 print(f"Google Maps: https://www.google.com/maps?q={current_lat},{current_lon}")
#     except Exception as e:
#         print("Error reading serial:", e)

#     root.after(1000, update_data)  # Call this function every 1 second

# update_data()
# root.mainloop()
import tkinter as tk
from tkinter import messagebox
import serial
import webbrowser
import re

# Replace with your actual Arduino COM port
SERIAL_PORT = 'COM3'  
BAUD_RATE = 9600

def parse_lat_long(nmea_sentence):
    # Example: $GNGGA,070516.000,1644.86185,N,08141.01355,E,...
    match = re.match(r'^\$GNGGA,\d+\.\d+,(?P<lat>\d+\.\d+),N,(?P<lon>\d+\.\d+),E,', nmea_sentence)
    if match:
        raw_lat = float(match.group('lat'))
        raw_lon = float(match.group('lon'))

        # Convert NMEA to decimal degrees
        lat_deg = int(raw_lat / 100)
        lat_min = raw_lat - (lat_deg * 100)
        lat = lat_deg + (lat_min / 60)

        lon_deg = int(raw_lon / 100)
        lon_min = raw_lon - (lon_deg * 100)
        lon = lon_deg + (lon_min / 60)

        return round(lat, 6), round(lon, 6)
    return None, None

class GPSApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Live GPS Tracker")
        self.root.geometry("400x200")

        self.lat_label = tk.Label(root, text="Latitude: ", font=("Helvetica", 12))
        self.lat_label.pack(pady=10)

        self.lon_label = tk.Label(root, text="Longitude: ", font=("Helvetica", 12))
        self.lon_label.pack(pady=10)

        self.map_button = tk.Button(root, text="Open in Google Maps", command=self.open_map)
        self.map_button.pack(pady=10)

        self.current_lat = None
        self.current_lon = None

        try:
            self.ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        except serial.SerialException:
            messagebox.showerror("Error", f"Could not open port {SERIAL_PORT}")
            self.root.destroy()
            return

        self.update_gps()

    def update_gps(self):
        if self.ser.in_waiting:
            line = self.ser.readline().decode(errors='ignore').strip()
            if line.startswith("$GNGGA"):
                lat, lon = parse_lat_long(line)
                if lat and lon:
                    self.current_lat = lat
                    self.current_lon = lon
                    self.lat_label.config(text=f"Latitude: {lat}")
                    self.lon_label.config(text=f"Longitude: {lon}")
        self.root.after(1000, self.update_gps)

    def open_map(self):
        if self.current_lat and self.current_lon:
            url = f"https://www.google.com/maps?q={self.current_lat},{self.current_lon}"
            webbrowser.open(url)
        else:
            messagebox.showinfo("Info", "Waiting for valid GPS data...")

if __name__ == "__main__":
    root = tk.Tk()
    app = GPSApp(root)
    root.mainloop()
