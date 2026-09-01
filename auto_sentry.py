import RPi.GPIO as GPIO
import time
from adafruit_servokit import ServoKit

# --- HARDWARE & TIMING SETUP ---
RELAY_PIN = 18  
LIGHT_DURATION = 10.0 

TARGET_ZONES = {
    4:  0,    
    17: 45,   
    27: 90,   
    22: 135,  
    23: 180,  
    24: 245,  
    25: 270   
}

SENSOR_PINS = list(TARGET_ZONES.keys())

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

GPIO.setup(RELAY_PIN, GPIO.OUT)
GPIO.output(RELAY_PIN, GPIO.LOW)

for pin in SENSOR_PINS:
    GPIO.setup(pin, GPIO.IN)

print("Waking up Sentry Turret [Center of Mass Tracking]...")
kit = ServoKit(channels=16)

kit.servo[0].actuation_range = 270
kit.servo[0].set_pulse_width_range(500, 2500)
kit.servo[1].angle = 90

current_angle = 135
kit.servo[0].angle = current_angle

last_motion_time = 0 

print("Scanning. Press CTRL+C to exit.")

# --- MAIN TRACKING LOOP ---
try:
    while True:
        active_angles = []
        
        # 1. Read the entire array and collect all firing angles
        for pin in SENSOR_PINS:
            if GPIO.input(pin) == GPIO.HIGH:
                active_angles.append(TARGET_ZONES[pin])
        
        # 2. If at least one sensor fired, calculate the Center of Mass
        if len(active_angles) > 0:
            
            # Math: Sum of all active angles divided by the number of active sensors
            target_angle = int(sum(active_angles) / len(active_angles))
            
            # Update stopwatch and fire lights
            last_motion_time = time.time()
            GPIO.output(RELAY_PIN, GPIO.HIGH)
            
            # Move servo if the center of mass changed
            if target_angle != current_angle:
                print(f"[TRACKING] Multiple hits. Averaged target to: {target_angle}°")
                kit.servo[0].angle = target_angle
                current_angle = target_angle
                
                # Tiny physical pause to let the motor finish moving
                time.sleep(0.2) 
        
        # 3. Check Light Timeout
        else:
            if (time.time() - last_motion_time) > LIGHT_DURATION:
                GPIO.output(RELAY_PIN, GPIO.LOW)
            
        time.sleep(0.05) # Keep CPU cool

except KeyboardInterrupt:
    print("\nPowering down.")
    GPIO.output(RELAY_PIN, GPIO.LOW)
    kit.servo[0].angle = 135
    GPIO.cleanup()
