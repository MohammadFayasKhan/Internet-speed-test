# Internet Speed Test
# This script measures your current download and upload internet speeds
# and displays them in a human-readable Mbps format.

import math
import speedtest

def bytes_to_mb(size_bytes):
    """Convert raw bytes to a human-readable Mbps string."""
    i = int(math.floor(math.log(size_bytes, 1024)))
    power = math.pow(1024, i)
    size = round(size_bytes / power, 2)
    return f"{size} Mbps"

# Initialize speedtest and connect to the best server
wifi = speedtest.Speedtest()

# Measure download speed
print("Getting Download Speed...")
download_speed = wifi.download()

# Measure upload speed
print("Getting Upload Speed...")
upload_speed = wifi.upload()

# Display results
print(f"\nDownload : {bytes_to_mb(download_speed)}")
print(f"Upload   : {bytes_to_mb(upload_speed)}")