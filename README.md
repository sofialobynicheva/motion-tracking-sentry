# Motion-Tracking Spotlight System

An automated, 12V off-grid motion-tracking spotlight driven by a Raspberry Pi Zero 2 WH. The system utilizes a multi-directional sensor array to calculate target centroids and dynamically position a high-torque servo gimbal via a dedicated I2C PWM driver.

## System Architecture

- **Brain:** Raspberry Pi Zero 2 WH (Python control environment)
- **Sensor Array:** HC-SR501 pyroelectric PIR sensors arranged in a custom 3D-printed octagonal housing for near-omnidirectional coverage.
- **Actuation:** Yahbooom 2-DOF metal servo gimbal powered via a MakerFocus 16-channel PWM driver (12-bit resolution, utilizing I2C communication to offload timing from the Pi OS).
- **Power & Isolation:** 12V DC input stepped down to a stable 5V rail via an XL4015 DC-DC buck converter. The high-draw lamp circuit is switched through a 10A optocoupler-isolated relay to prevent inductive kickback and protect the Raspberry Pi GPIO pins.

## Repository Scripts

1. **`auto_sentry.py`**: The primary control loop. It continuously polls the PIR sensor array, calculates a center-of-mass trajectory when multiple sensors trigger simultaneously, updates the PWM angle, and manages the light activation timeout.
2. **`debug_sensors.py`**: A diagnostic tool that outputs a real-time ASCII matrix of the 7-sensor layout to troubleshoot physical alignment and field-of-view overlaps.
3. **`test_servo.py`**: A calibration script used to initialize the Servo HAT, map the 270-degree pan sweep, and safely test gimbal movement bounds.
