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

def does_ip_exist(ip):
    """
    check if ip "exists" in the network
    :param ip
    :return: True if
    """


while True:
    ip = input("enter ip: ")
    if (not is_valid_ip(ip)):
        print("invalid ip, please try again")
        break





