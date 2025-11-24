import glob
import time
import subprocess

def get_report_datetime():
    return {"value": time.strftime("%Y-%m-%d %H:%M:%S")}

def get_hostname():
    try:
        with open("/proc/sys/kernel/hostname", "r") as f:
            return {"value": f.read().strip()}
    except:
        return {"value": "Erreur"}

def get_kernel_version():
    try:
        with open("/proc/version", "r") as f:
            return f.read().strip()
    except:
        return "Erreur"

def get_uptime():
    try:
        with open("/proc/uptime", "r") as f:
            seconds = float(f.read().split()[0])
            h = int(seconds // 3600)
            m = int((seconds % 3600) // 60)
            return f"{h}h {m}min"
    except:
        return "Erreur"

def get_memory_info():
    mem = {}
    try:
        with open("/proc/meminfo", "r") as f:
            for line in f:
                key, value = line.split(":")
                mem[key.strip()] = value.strip()
        return mem
    except:
        return {}

def get_network_info():
    data = {}
    try:
        with open("/proc/net/dev", "r") as f:
            lines = f.read().splitlines()[2:]
            for line in lines:
                iface, stats = line.split(":")
                stats = stats.split()
                data[iface.strip()] = {
                    "rx": int(stats[0]),
                    "tx": int(stats[8])
                }
        return data
    except:
        return data

def get_disk_info():
    disks = []
    try:
        result = subprocess.run(
            ["df", "-h", "--output=source,size,used,avail,pcent,target"],
            capture_output=True,
            text=True
        )
        lines = result.stdout.splitlines()[1:]  # sauter l'en-tête

        for line in lines:
            parts = line.split()
            if len(parts) == 6:
                disks.append({
                    "filesystem": parts[0],
                    "size": parts[1],
                    "used": parts[2],
                    "avail": parts[3],
                    "percent": parts[4],
                    "mount": parts[5],
                })
        return disks
    except:
        return []

def get_temperature_info():
    temps = {}
    zones = glob.glob("/sys/class/thermal/thermal_zone*/temp")
    for path in zones:
        name = path.split("/")[-2]
        try:
            val = int(open(path).read().strip()) / 1000
            temps[name] = f"{val:.1f}°C"
        except:
            temps[name] = "Erreur"
    return temps

def get_power_info():
    power = {}
    supplies = glob.glob("/sys/class/power_supply/*")
    for item in supplies:
        name = item.split("/")[-1]
        power[name] = {}
        for key in ["status", "capacity", "online"]:
            try:
                path = f"{item}/{key}"
                with open(path, "r") as f:
                    value = f.read().strip()
                power[name][key] = value
            except:
                power[name][key] = "N/A"
    return power

def get_process_list():
    results = []
    try:
        result = subprocess.run(
            ["ps", "-eo", "pid,user,%cpu,%mem,comm", "--sort=-%cpu"],
            capture_output=True,
            text=True
        )

        lines = result.stdout.splitlines()[1:21]  # ignorer l'en-tête + 20 lignes
        for line in lines:
            results.append(line.split())
        return results
    except:
        return []

def get_web_services_info():
    return {
        "http_80": "Erreur",
        "https_443": "Erreur"
    }

def collect_all_metrics():
    return {
        "general": {
            "report_datetime": get_report_datetime(),
            "hostname": get_hostname(),
            "kernel": get_kernel_version(),
            "uptime": get_uptime(),
        },
        "memory": get_memory_info(),
        "network": get_network_info(),
        "disk": get_disk_info(),
        "temperature": get_temperature_info(),
        "power": get_power_info(),
        "process": get_process_list(),
        "web": get_web_services_info()
    }
