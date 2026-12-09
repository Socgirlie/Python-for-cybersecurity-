
# Failed Login Detector
# Beginner Cybersecurity Project

login_attempts = [
    {"username": "doreen", "status": "failed"},
    {"username": "admin", "status": "success"},
    {"username": "doreen", "status": "failed"},
    {"username": "student", "status": "success"},
    {"username": "doreen", "status": "failed"}
]

failed_count = 0

for attempt in login_attempts:

    if attempt["status"] == "failed":
        failed_count += 1

print("FAILED LOGIN DETECTOR")
print("---------------------")

print("Total failed logins:", failed_count)

if failed_count >= 3:
    print("ALERT: Multiple failed login attempts detected!")
else:
    print("No suspicious login activity detected.")
  
