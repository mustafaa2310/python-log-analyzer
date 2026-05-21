ip_count = {}

with open("logs.txt", "r") as file:
    logs = file.readlines()

for log in logs:
    if "FAILED LOGIN" in log:

        ip = log.split("from ")[1].strip()

        if ip in ip_count:
            ip_count[ip] += 1
        else:
            ip_count[ip] = 1

print("\nSuspicious Activity Detected")
print("-----------------------------")

for ip, count in ip_count.items():
    print(f"IP Address: {ip}")
    print(f"Failed Attempts: {count}\n")