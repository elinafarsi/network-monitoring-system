پروژه تحلیل ترافیک شبکه
---

*معرفی پروژه
این پروژه با هدف طراحی و پیاده‌سازی یک سیستم مانیتورینگ و تحلیل ترافیک شبکه انجام شده است.  
سیستم قادر است بسته‌های شبکه را به‌صورت Real-Time دریافت کرده، آن‌ها را تحلیل کند، رفتارهای مشکوک را شناسایی نماید و نتایج را در قالب یک داشبورد گرافیکی تحت وب نمایش دهد.

---

 *اهداف پروژه
- جمع‌آوری ترافیک شبکه به‌صورت زنده (Real-Time)
- استخراج اطلاعات کلیدی بسته‌های شبکه
- تحلیل آماری ترافیک
- شناسایی رفتارهای مشکوک مانند:
  - Port Scan
  - ترافیک غیرعادی
- ذخیره‌سازی اطلاعات و هشدارها
- نمایش نتایج در داشبورد گرافیکی قابل فهم

---

* معماری سیستم
معماری پروژه به‌صورت ماژولار طراحی شده است.

Packet Capture  →  Traffic Analysis & IDS  →  Database  →  Backend API  →  Dashboard

---

* ساختار فایل‌های پروژه
network_monitoring_system/
>packet_capture.py
>traffic_analysis.py
>db.py
>app.py
>index.html
>script.js
>requirements.txt
>README.md

---

* ابزارها و فناوری‌های استفاده‌شده
- Python
- Scapy
- Flask
- SQLite
- HTML / JavaScript
- Chart.js

---

* نحوه نصب و اجرا

* نصب پیش‌نیازها
pip install -r requirements.txt

* اجرای Backend
python app.py

* اجرای Packet Capture (با دسترسی Administrator)
python packet_capture.py

*اجرای داشبورد
فایل index.html را در مرورگر باز کنید.

---

* تست پروژه
ping google.com
یا
nmap localhost

---

*نتیجه‌گیری
این پروژه یک سیستم ساده اما کاربردی برای مانیتورینگ و تحلیل ترافیک شبکه است که می‌تواند پایه‌ای برای توسعه سیستم‌های تشخیص نفوذ پیشرفته‌تر باشد.

---
