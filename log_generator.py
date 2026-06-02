import time
import random
from datetime import datetime

def generate_mock_logs():
    ip_list = ["192.168.1.50", "10.0.0.12", "172.16.254.1", "192.168.1.99"]
    print("🚀 Log generator running... Press Ctrl+C to stop.")
    
    while True:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ip = random.choice(ip_list)
        
        if random.random() < 0.3:
            log_line = f"{timestamp} - IP: {ip} - Event: Failed Password for user root\n"
        else:
            log_line = f"{timestamp} - IP: {ip} - Event: Successful Login for user admin\n"
            
        with open("auth.log", "a") as f:
            f.write(log_line)
            
        print(f"Generated: {log_line.strip()}")
        time.sleep(2)

if __name__ == "__main__":
    generate_mock_logs()