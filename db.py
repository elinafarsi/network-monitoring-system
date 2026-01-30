import sqlite3
from datetime import datetime

conn = sqlite3.connect("network.db", check_same_thread=False)
cursor = conn.cursor()

# ... (بخش ساخت جدول‌ها بدون تغییر می‌ماند) ...

def save_packet(src, dst, proto, size):
    cursor.execute(
        "INSERT INTO packets VALUES (NULL, ?, ?, ?, ?, ?)",
        (src, dst, proto, size, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )
    conn.commit()

def save_alert(ip, reason):
    cursor.execute(
        "INSERT INTO alerts VALUES (NULL, ?, ?, ?)",
        (ip, reason, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )
    conn.commit()
    print(f"[ALERT] {ip} | {reason}")