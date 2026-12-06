import RPi.GPIO as GPIO
import time

# Set up GPIO mode
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

LED_PIN = 23
GPIO.setup(LED_PIN, GPIO.OUT)

try:
  while True:
    GPIO.output(LED_PIN, GPIO.HIGH)  # Turn LED on
    time.sleep(1)
    GPIO.output(LED_PIN, GPIO.LOW)  # Turn LED off
    time.sleep(1)

except KeyboardInterrupt:
  GPIO.cleanup()