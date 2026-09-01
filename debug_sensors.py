import RPi.GPIO as GPIO
import time

# Map the BCM GPIO Pins in physical order from Left to Right
# [Far Left, Center-Left, Center, Center-Right, Far Right]
SENSOR_ORDER = [4, 17, 27, 22, 23, 24, 25]

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

for pin in SENSOR_ORDER:
    GPIO.setup(pin, GPIO.IN)

print("Starting Sensor Matrix Debugger...")
print("Walk in front of the array. Press CTRL+C to exit.\n")
print("LEFT <-----------------------------------> RIGHT")

try:
    while True:
        # Create an empty list to hold the current state of all 7 sensors
        matrix = []
        
        # Read every sensor instantly
        for pin in SENSOR_ORDER:
            if GPIO.input(pin) == GPIO.HIGH:
                matrix.append("[ X ]") # X means motion detected!
            else:
                matrix.append("[   ]") # Empty means clear
        
        # Join the list into a single visual string
        visual_display = "".join(matrix)
        
        # Only print if AT LEAST ONE sensor sees something (keeps screen clean)
        if "[ X ]" in visual_display:
            print(visual_display)
            
        # Tiny pause so the screen doesn't scroll at light-speed
        time.sleep(0.2)

except KeyboardInterrupt:
    print("\nDebugger stopped.")
    GPIO.cleanup()
