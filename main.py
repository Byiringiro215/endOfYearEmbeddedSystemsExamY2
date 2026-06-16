import utils.http_session
import utils.transport
import utils.session
import serial
import paho.mqtt.client as mqtt

SERIAL_PORT = "COM7"
BAUD_RATE = 9600
BROKER = "broker.benax.rw"
TOPIC = "sensor_byiringiro_emmanuel"

ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)

client = mqtt.Client()
client.connect(BROKER, 1883, 60)

print("Monitoring temperature...\n")

while True:
    data = ser.readline().decode().strip()

    if data:
        try:
            temp = float(data)  # Ensure it's a valid temperature

            print(f"Temperature: {temp} °C")

            client.publish(TOPIC, str(temp))

            print(f"Published to MQTT topic '{TOPIC}'")

        except ValueError:
            print("Invalid data received:", data)