from collections import defaultdict
from db import save_packet, save_alert
import time

packet_count = defaultdict(int)
port_tracker = defaultdict(set)

TRAFFIC_THRESHOLD = 100
PORT_SCAN_THRESHOLD = 10
TIME_WINDOW = 10

last_reset = time.time()

def process_packet(packet):
    global last_reset

    src_ip = packet["IP"].src
    dst_ip = packet["IP"].dst
    protocol = packet.proto
    size = len(packet)

    packet_count[src_ip] += 1

    if packet.haslayer("TCP"):
        port_tracker[src_ip].add(packet["TCP"].dport)

    save_packet(src_ip, dst_ip, protocol, size)

    if packet_count[src_ip] == TRAFFIC_THRESHOLD:
        save_alert(src_ip, "Abnormal Traffic Detected")

    if len(port_tracker[src_ip]) >= PORT_SCAN_THRESHOLD:
        save_alert(src_ip, "Possible Port Scan Detected")

    if time.time() - last_reset > TIME_WINDOW:
        packet_count.clear()
        port_tracker.clear()
        last_reset = time.time()
