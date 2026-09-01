from adafruit_servokit import ServoKit
import time

print("Initializing the Servo HAT...")
kit = ServoKit(channels=16)

# --- PAN SERVO (Channel 0) ---
# Set for your 270-degree sweep
kit.servo[0].actuation_range = 270
kit.servo[0].set_pulse_width_range(500, 2500)

# --- TILT SERVO (Channel 1) ---
# Left at default 180-degree range for safety. 
# 90 degrees should be perfectly level.

print("Testing Pan and Tilt. Press CTRL+C to stop.")
try:
    while True:
        print("Pan: Far Left (0°) | Tilt: Level (90°)")
        kit.servo[0].angle = 0
        kit.servo[1].angle = 90
        time.sleep(2.0)
        
        print("Pan: Center (135°) | Tilt: Aiming Up (135°)")
        kit.servo[0].angle = 135
        kit.servo[1].angle = 135
        time.sleep(2.0)
        
        print("Pan: Far Right (270°) | Tilt: Level (90°)")
        kit.servo[0].angle = 270
        kit.servo[1].angle = 90
        time.sleep(2.0)
        
except KeyboardInterrupt:
    print("\nTest stopped. Resetting both to center.")
    kit.servo[0].angle = 135  # Center for Pan
    kit.servo[1].angle = 90   # Center for Tilt
