from scanner import scan_network
from detector import load_trusted_devices, detect_intruders
from blocker import block_device

def main():
    ip_range = "192.168.137.0/24"

    print("🔍 Scanning network...\n")

    devices = scan_network(ip_range)
    print("Devices found:", devices)

    trusted_macs = load_trusted_devices()

    intruders = detect_intruders(devices, trusted_macs)

    if intruders:
        print("\n⚠ ALERT: Intruder detected!\n")
        for device in intruders:
            block_device(device)
    else:
        print("\n✅ No intruders found.")


if __name__ == "__main__":
    main()