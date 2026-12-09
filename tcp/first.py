from scapy.all import *


def is_valid_ip(ip):
    """
    check if ip is a valid ip
    :param ip
    :return: True if valid ,else False
    """
    parts = ip.split(".")
    res = True
    if len(parts) != 4:  # Must have exactly 4 parts
        res = False
    else:
        for part in parts:
            # Check if the part is purely digits (rejects empty strings, spaces, or negatives)
            if not part.isdigit():
                res = False
            else:
                # Reject leading zeros (e.g., "01" is invalid, "0" is valid)
                if len(part) > 1 and part.startswith("0"):
                    res = False
                else:
                    num = int(part) # Convert to integer and check range 0-255
                    if num < 0 or num > 255:
                        res = False

    return res

def HostExists(ip):
    """
    Check whether a host responds to ARP on the local network.
    """
    if ip == "127.0.0.1":
        return True

    pack = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=ip)

    answered, unanswered = srp(pack, timeout=2, verbose=False)

    return len(answered) > 0


def ScanPorts(ip):
    """
    Scan TCP ports 20-1024 and print open ports.
    """
    pack = IP(dst=ip) / TCP(dport=(20, 1024), flags="S")

    answered, unanswered = sr(pack, timeout=3, inter=0.02, verbose=False)

    for sent, received in answered:
        if TCP in received and received[TCP].flags == "SA":
            print("Open port:", sent[TCP].dport)


while True:
    ip = input("enter ip: ")

    if (not is_valid_ip(ip)):
        print("invalid ip, please try again")
        continue

    if not HostExists(ip):
        print("Host did not respond, please try again")
        continue

    print("Host found")
    print("Scanning ports...")
    ScanPorts(ip)
    print("Scan completed")
    break




