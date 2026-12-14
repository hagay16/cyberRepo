def is_valid_ip(ip):
    """
    Check if an IP is a valid IP address
    :return: True if valid, otherwise False
    """
    parts = ip.split(".")
    res = True

    if len(parts) != 4:
        res = False
    else:
        for part in parts:
            if not part.isascii() or not part.isdigit():
                res = False
            else:
                if len(part) > 1 and part.startswith("0"):
                    res = False
                else:
                    num = int(part)
                    if num < 0 or num > 255:
                        res = False

    return res


def check_match(ip, destination, mask):
    """
    Check whether an IP belongs to a given network
    :param ip: User IP
    :param destination: Network destination
    :param mask: Network mask
    :return: True if the addresses match
    """
    ip_parts = ip.split(".")
    destination_parts = destination.split(".")
    mask_parts = mask.split(".")

    for i in range(4):
        if (int(ip_parts[i]) & int(mask_parts[i])) != int(destination_parts[i]):
            return False

    return True


def check_route_table(ip):
    """
    Find the interface for a destination IP
    :param ip: User IP
    :return: Interface IP address
    """
    with open("route_table.txt", "r") as file:
        lines = reversed(file.readlines())

    for line in lines:
        destination, mask, interface = line.split()

        if check_match(ip, destination, mask):
            return interface

    return None


while True:
    ip = input("Enter IP: ")

    if not is_valid_ip(ip):
        print("Invalid IP, please try again")
        continue

    print("Interface:", check_route_table(ip))