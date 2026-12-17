from scapy.all import *
import sys


#tagril 1
"""pack = IP(dst="www.facebook.com")/ICMP(type="echo-request", id=6767)
pack.show()
response = sr1(pack)
response.show()"""


#targil 2
"""pack1 = IP(dst="www.facebook.com")/ICMP(type="echo-request", id=6767)
pack2 = IP(dst="www.facebook.com")/ICMP(type="echo-request", id=1000)
packets = [pack1,pack2]

responses,unanswered = sr(packets)
responses[0][1].show()
responses[1][1].show()"""

#targil 3
"""try:
    ip = sys.argv[1]
except Exception as e:
    print("Enter only ip after file name")
    sys.exit(1)

pack1 = IP(dst=f"{ip}")/ICMP(type="echo-request", id=6767)
pack2 = IP(dst=f"{ip}")/ICMP(type="echo-request", id=6768)
pack3 = IP(dst=f"{ip}")/ICMP(type="echo-request", id=6769)
pack4 = IP(dst=f"{ip}")/ICMP(type="echo-request", id=6770)
packets = [pack1,pack2,pack3,pack4]

responses,unanswered = sr(packets)"""

#targil 4
try:
    ip = sys.argv[1]
    amount = sys.argv[2]
except Exception as e:
    print("Enter only ip after file name")
    sys.exit(1)
amount = int(amount)
packets = IP(dst=f"{ip}")/ICMP(type="echo-request", id=(1000, 1000+amount-1))
responses, unanswered = sr(packets)