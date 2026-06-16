# 🌡 IoT Temperature Monitoring System  
**Arduino + MQTT + Python + Web Dashboard**

---

## 👤 Author  
BYIRINGIRO EMMANUEL

---

## 📌 Project Overview  

This project is an end-to-end IoT temperature monitoring system that reads temperature data from a DHT11 sensor, displays it on an LCD screen, sends it to a PC via serial communication, publishes it to an MQTT broker, and finally visualizes it in real-time using a web-based dashboard.

---

## 🧠 System Architecture  

### Data Flow
DHT11 Sensor
↓
Arduino Uno
(LCD Display + Serial Output)
↓ USB Serial
Python PC Program
(Reads + Publishes MQTT)
↓ Internet
MQTT Broker (broker.benax.rw)
↓ WebSocket
HTML Dashboard (Live UI)

---

## ⚙️ Features  

### 🔌 Arduino Side  
- Reads temperature using DHT11 sensor  
- Displays candidate name (scrolling if long) on LCD  
- Displays temperature on LCD  
- Sends temperature via Serial Monitor  

---

### 💻 Python PC Side  
- Reads serial data from Arduino  
- Converts data to float  
- Publishes data to MQTT broker  
- Shows real-time values in terminal  

---

### ☁️ MQTT System  
- Broker: broker.benax.rw  
- Topic:
---

### 🌐 Web Dashboard  
- Live temperature monitoring  
- Real-time MQTT updates  
- Modern UI with animations  
- Color indicators:
  - 🔵 Cold (< 20°C)  
  - 🟢 Normal (20–30°C)  
  - 🔴 Hot (> 30°C)  

---

## 🧰 Hardware Requirements  
- Arduino Uno  
- DHT11 Temperature Sensor  
- 16x2 LCD (I2C)  
- USB Cable  
- PC (Windows/Linux)  

---

## 💾 Software Requirements  
- Arduino IDE  
- Python 3.x  

### Python Libraries

- Web browser (Chrome recommended)

---

## 🔌 Circuit Connections  

### DHT11 → Arduino

| Pin | Connection |
|-----|------------|
| VCC | 3.3V |
| GND | GND |
| DATA | Pin 2 |

---

### LCD (I2C)

| Pin | Arduino |
|-----|--------|
| VCC | 5V |
| GND | GND |
| SDA | A4 |
| SCL | A5 |

---

## 🧾 Arduino Code Summary  

- Reads temperature every 1 second  
- Displays it on LCD  
- Sends via Serial:

```cpp
Serial.println(temp);
