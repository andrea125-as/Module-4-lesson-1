
# HC-SR04 Ultrasonic Distance Alert

## Project Description
This project uses an Arduino Uno and an HC-SR04 ultrasonic sensor to measure the distance of nearby objects. When an obstacle is closer than the set threshold, an LED and buzzer activate as a warning.

## Objectives
- Measure distance using an HC-SR04 sensor.
- Understand TRIG and ECHO signals.
- Display distance readings in the Serial Monitor.
- Activate an LED and buzzer when an obstacle is too close.
- Modify the distance threshold.

## Components
1. Arduino Uno
2. HC-SR04 ultrasonic sensor
3. LED
4. 220Ω resistor
5. Buzzer
6. Jumper wires

## Circuit Connections

| Component | Arduino Connection |
|---|---|
| HC-SR04 VCC | 5V |
| HC-SR04 GND | GND |
| HC-SR04 TRIG | D9 |
| HC-SR04 ECHO | D10 |
| LED anode (+) | 220Ω resistor → D8 |
| LED cathode (-) | GND |
| Buzzer positive (+) | D7 |
| Buzzer negative (-) | GND |

## How It Works
1. The HC-SR04 sends an ultrasonic signal.
2. The sensor receives the reflected signal.
3. The Arduino calculates the distance.
4. The distance appears in the Serial Monitor.
5. If the obstacle is closer than the threshold, the LED and buzzer activate.
6. If the obstacle is outside the threshold, both turn OFF.

## Modification Challenge
The original warning threshold is 20 cm.

The threshold can be changed to observe how the warning distance changes.

Example:
- 15 cm threshold: warning activates below 15 cm.
- 30 cm threshold: warning activates below 30 cm.

## Expected Test Observations
- Distance appears in the Serial Monitor.
- LED activates when an obstacle is close.
- Buzzer activates when an obstacle is close.
- Threshold can be modified.

## Files Included
- diagram.json - Wokwi circuit layout
- sketch.ino - Arduino program
- app.py - Streamlit simulation
- README.md - Project documentation

## How to Run the Streamlit App
1. Install Streamlit using `pip install streamlit`.
2. Open the project folder.
3. Run `streamlit run app.py`.

## Troubleshooting
- Check TRIG and ECHO pin numbers.
- Make sure the sensor has 5V and GND.
- Check the Serial Monitor for distance readings.
- Check LED polarity and the 220Ω resistor.
- Verify the buzzer connections.
- Make sure all GND connections are common.

**Note:** The Streamlit app is a visual simulation only. The Arduino sketch controls the actual circuit in Wokwi.
