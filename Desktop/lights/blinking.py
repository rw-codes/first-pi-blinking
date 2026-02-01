from RPi import GPIO
import time

LedPin = 17
MCShort = 0.5
MCLong = 1.0
MCPause = 2.0

def print_mesige():
    print("poop")

def setup():
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(LedPin, GPIO.OUT, initial=GPIO.HIGH)

def main():
    print_mesige()
    
    while True:
        # print("Led on")
        # GPIO.output(LedPin, GPIO.LOW)
        # time.sleep(2)
        # print("Led off")
        # GPIO.output(LedPin, GPIO.HIGH)
        # time.sleep(0.3)
        # GPIO.output(LedPin, GPIO.LOW)
        # time.sleep(0.3)
        # GPIO.output(LedPin, GPIO.HIGH)
        # time.sleep(0.3)
        # GPIO.output(LedPin, GPIO.LOW)
        # time.sleep(0.3)
        # GPIO.output(LedPin, GPIO.HIGH)
        # time.sleep(1)
        GPIO.output(LedPin, GPIO.LOW)
        time.sleep(MCLong)
        GPIO.output(LedPin, GPIO.HIGH)
        time.sleep(MCLong)
        GPIO.output(LedPin, GPIO.LOW)
        time.sleep(MCLong)
        GPIO.output(LedPin, GPIO.HIGH)
        time.sleep(MCLong)
        GPIO.output(LedPin, GPIO.LOW)
        time.sleep(MCLong)
        GPIO.output(LedPin, GPIO.HIGH)
        time.sleep(MCLong)
        GPIO.output(LedPin, GPIO.LOW)
        time.sleep(MCLong)
        GPIO.output(LedPin, GPIO.HIGH)
        time.sleep(MCShort)
        GPIO.output(LedPin, GPIO.LOW)
        time.sleep(MCShort)
        GPIO.output(LedPin, GPIO.HIGH)
        time.sleep(MCShort)
        GPIO.output(LedPin, GPIO.LOW)
        time.sleep(MCShort)
        GPIO.output(LedPin, GPIO.HIGH)
        time.sleep(MCShort)
        GPIO.output(LedPin, GPIO.LOW)
        time.sleep(2)

def destroy():
    GPIO.output(LedPin, GPIO.HIGH)
    GPIO.cleanup()

if __name__ == "__main__":
    setup()
    try:
        main()
    except KeyboardInterrupt:
        destroy()