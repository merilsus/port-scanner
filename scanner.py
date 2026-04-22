import socket
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

# Common services dictionary
services = {
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS"
}

# User input
target = input("Enter target (IP or domain): ")
start_port = int(input("Enter start port: "))
end_port = int(input("Enter end port: "))

# Resolve domain to IP
try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print("Invalid hostname")
    exit()

print(f"\nScanning target: {target} ({target_ip})")
print(f"Port range: {start_port} - {end_port}")
print("-" * 50)

start_time = datetime.now()

# Scan function
def scan(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        result = s.connect_ex((target_ip, port))

        if result == 0:
            service = services.get(port, "Unknown")
            output = f"[OPEN] Port {port} → {service}"
            print(output)

            # Save to file
            with open("results.txt", "a") as f:
                f.write(output + "\n")

        s.close()
    except:
        pass

# Multithreading
with ThreadPoolExecutor(max_workers=100) as executor:
    executor.map(scan, range(start_port, end_port + 1))

end_time = datetime.now()
duration = end_time - start_time

print("\nScan completed!")
print(f"Time taken: {duration}")