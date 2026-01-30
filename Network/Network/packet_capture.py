from scapy.all import sniff
from traffic_analysis import process_packet

print("[*] Packet Capture Started (Real-Time)...")

def packet_handler(packet):
    if packet.haslayer("IP"):
        process_packet(packet)

sniff(prn=packet_handler, store=False)
