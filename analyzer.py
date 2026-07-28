print("Security Log Analyzer")
print("---------------------")
print("Starting security analysis...")
print()

success_count = 0
failed_count = 0
failed_ips = {}

with open("sample_auth.log", "r") as log_file:
    for line in log_file:
        if "SUCCESS" in line:
            success_count += 1
        elif "FAILED" in line:
            failed_count += 1
            if "ip=" in line:
                ip_address = line.split("ip=")[1].strip()
                if ip_address in failed_ips:
                    failed_ips[ip_address] += 1
                else:
                    failed_ips[ip_address] = 1

print("Analysis Results")
print("----------------")
print("Successful logins:", success_count)
print("Failed logins:", failed_count)
print("Failed IP Addresses:")
for ip, count in failed_ips.items():
    print(f"  {ip}: {count} failed attempts")

    print()
print("Security Alerts")
print("---------------")

alert_threshold = 5

for ip, count in failed_ips.items():
    if count >= alert_threshold:
        print(f"ALERT: Potential brute-force activity detected from {ip}")
        print(f"Failed attempts: {count}")