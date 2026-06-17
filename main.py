import time
import RPi.GPIO as GPIO
import smbus2
from datetime import datetime

# ----------------------------
# GPIO SETUP
# ----------------------------
BUZZER = 17
LED = 27

GPIO.setmode(GPIO.BCM)
GPIO.setup(BUZZER, GPIO.OUT)
GPIO.setup(LED, GPIO.OUT)

# ----------------------------
# RTC SETUP (DS3231)
# ----------------------------
bus = smbus2.SMBus(1)
RTC_ADDRESS = 0x68

def bcd_to_decimal(bcd):
    return (bcd // 16) * 10 + (bcd % 16)

def read_time():
    data = bus.read_i2c_block_data(RTC_ADDRESS, 0x00, 7)

    seconds = bcd_to_decimal(data[0])
    minutes = bcd_to_decimal(data[1])
    hours = bcd_to_decimal(data[2])

    return hours, minutes, seconds

# ----------------------------
# MEDICINE SCHEDULE
# ----------------------------
# Add your medicine times here (24-hour format)
MEDICINE_TIMES = [
    (8, 0),   # 08:00 AM
    (14, 0),  # 02:00 PM
    (20, 0)   # 08:00 PM
]

# ----------------------------
# MAIN LOOP
# ----------------------------
print("Smart Medicine Reminder Started...")

try:
    while True:
        hour, minute, second = read_time()
        print(f"Current Time: {hour}:{minute}:{second}")

        for med_time in MEDICINE_TIMES:
            if hour == med_time[0] and minute == med_time[1] and second == 0:

                print("MEDICINE TIME!")

                # LED ON
                GPIO.output(LED, GPIO.HIGH)

                # Buzzer ON
                GPIO.output(BUZZER, GPIO.HIGH)

                print("Take your medicine!")

                time.sleep(5)

                # OFF everything
                GPIO.output(LED, GPIO.LOW)
                GPIO.output(BUZZER, GPIO.LOW)

        time.sleep(1)

except KeyboardInterrupt:
    GPIO.cleanup()
    print("Program stopped.")