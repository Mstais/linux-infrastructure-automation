# Linux Infrastructure Automation Tool

A self-directed IT automation project demonstrating remote infrastructure monitoring and management using Python and Linux.

## Project Overview
This tool establishes a secure SSH connection from a Windows workstation to a remote Ubuntu Linux Server instance to programmatically audit system health metrics. It parses live server data, handles regional localization bugs (comma vs. dot decimal formats), and flags critical resource bottlenecks.

## Key Features
- **Remote Execution:** Uses the `Paramiko` library to establish secure, programmatic SSH connections.
- **Disk Auditing:** Dynamically checks root filesystem capacity and warns if usage exceeds 80%.
- **CPU Monitoring:** Gathers real-time processor load statistics via `mpstat` and flags utilization spikes.
- **Robust Data Cleaning:** Programmatically handles regional system string outputs to ensure stable type casting (`str` to `float`).

## Tech Stack & Environment
- **Automation Language:** Python 3.x
- **Core Libraries:** `paramiko`
- **Hypervisor:** Microsoft Hyper-V (Type-1)
- **Target OS:** Ubuntu Linux Server 22.04 LTS
- **Linux Tools Used:** `awk`, `sed`, `sysstat` (`mpstat`), `df`

## How It Works
The main script executes a remote shell command to capture server metrics, filters the terminal output using Linux text-processing tools, and evaluates the results inside a conditional logic loop to generate an immediate status report (`[✅ OK]` or `[❌ WARNING]`).
