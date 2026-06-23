from scapy.all import *

packet_count = 0

def packet_callback(packet):
    global packet_count
    packet_count += 1

    if packet.haslayer(IP):
        print(f"\nPacket #{packet_count}")
        print(f"Source      : {packet[IP].src}")
        print(f"Destination : {packet[IP].dst}")

sniff(prn=packet_callback, count=50)