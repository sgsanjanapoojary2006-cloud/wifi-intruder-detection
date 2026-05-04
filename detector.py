import json

def load_trusted_devices():
    with open("trusted_devices.json", "r") as file:
        data = json.load(file)
    return data["devices"]


def detect_intruders(devices, trusted_macs):
    intruders = []

    print("\nConnected Devices:\n")

    for device in devices:
        if device["mac"] in trusted_macs:
            print(f"{device['ip']} | {device['mac']} | Trusted")
        else:
            print(f"{device['ip']} | {device['mac']} | ⚠ INTRUDER")
            intruders.append(device)

    return intruders