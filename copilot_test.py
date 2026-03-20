import subprocess

# Get the system uptime using subprocess.run()
result = subprocess.run(["uptime", "-p"], capture_output=True, text=True)
uptime = result.stdout

# Print the system uptime
print("System Uptime: " + uptime)