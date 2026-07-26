from scapy.all import *

# Function to process each captured packet
def packet_callback(packet):
    print("\n----------------------------")

    if packet.haslayer(IP):
        print("Source IP      :", packet[IP].src)
        print("Destination IP :", packet[IP].dst)
        print("Protocol       :", packet[IP].proto)

    if packet.haslayer(Raw):
        print("Payload        :", packet[Raw].load)

# Start capturing packets
print("Starting Network Sniffer...")
print("Press Ctrl + C to stop.\n")

sniff(prn=packet_callback, store=False)