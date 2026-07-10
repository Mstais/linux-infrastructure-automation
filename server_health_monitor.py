import paramiko

# --- YOUR LINUX CREDENTIALS ---
host_ip = "xxx.xx.xxx.xxx"  # Put the IP you found here
username = "xxxxxxxxxxxx"
password = "xxxxxxxxxxxx"

def run_linux_command(ssh_client, command):
    stdin, stdout, stderr = ssh_client.exec_command(command)
    return stdout.read().decode().strip()

try:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host_ip, username=username, password=password)
    print(f"--- SERVER HEALTH REPORT FOR {host_ip} --- \n")

    # 1. CHECK DISK USAGE
    disk_cmd = "df / | tail -1 | awk '{print $5}' | sed 's/%//'"
    disk_usage = int(run_linux_command(ssh, disk_cmd))
    
    if disk_usage > 80:
        print(f"[❌ WARNING] Disk Usage is critically high: {disk_usage}%")
    else:
        print(f"[✅ OK] Disk Usage is normal: {disk_usage}%")

    # 2. CHECK CPU LOAD
    cpu_cmd = "mpstat 1 1 | awk '/Average:/ {print 100 - $12}'"
    cpu_output = run_linux_command(ssh, cpu_cmd)
    
    # Replace comma with dot
    cpu_output_clean = cpu_output.replace(",", ".") 
    
    cpu_usage = float(cpu_output_clean)
    
    if cpu_usage > 75.0:
        print(f"[❌ WARNING] CPU Load is heavy: {cpu_usage}%")
    else:
        print(f"[✅ OK] CPU Load is normal: {cpu_usage}%")

    ssh.close()
    print("\n--- Monitor Check Complete ---")

except Exception as e:
    print(f"Error running health check: {e}")
