# 🔥 Arduino Flame and Temperature Alarm System

### An Arduino and Python Based Monitoring and Alert System

## 📌 About the Project

The Arduino Flame and Temperature Alarm System is a hardware-based monitoring project developed using Arduino UNO R4 Minima and Python.

The project combines flame detection, temperature and humidity monitoring, and alert functionality to help identify potentially unsafe environmental conditions.

It also demonstrates communication between Arduino and Python using serial communication.

## 🎯 Project Objectives

- Detect flame conditions using a flame sensor.
- Monitor temperature and humidity using a DHT11 sensor.
- Generate alerts when specified conditions are detected.
- Display sensor readings and system status on an LCD.
- Integrate Arduino with Python for monitoring and email notifications.

## 🔧 Hardware Components

| Component | Purpose |
|---|---|
| Arduino UNO R4 Minima | Main controller |
| Flame Sensor | Flame detection |
| DHT11 Sensor | Temperature and humidity monitoring |
| Buzzer | Audio alert |
| 16×2 I2C LCD | Display information |
| Push Button | Alarm reset |
| Breadboard | Circuit connections |
| Jumper Wires | Component connections |

## 💻 Software and Technologies

- Arduino IDE 2.3.7
- Visual Studio Code
- Embedded C/C++
- Python
- Serial Communication
- Gmail SMTP for email notifications

## ⚙️ Project Working

### 1. Flame Detection System

- The flame sensor detects the presence of a flame.
- Arduino processes the sensor signal.
- When a flame is detected, the buzzer is activated.
- The LCD displays the alarm status.
- The alarm remains active until the reset button is pressed.

### 2. Temperature and Humidity Monitoring

- The DHT11 sensor measures temperature and humidity.
- Arduino reads the sensor values.
- The readings are displayed and transmitted through serial communication.
- Python receives the information for further processing.

### 3. Python Email Alert System

- Python communicates with Arduino through the serial port.
- It receives temperature and humidity readings.
- When the configured temperature threshold is exceeded, Python sends an email notification.
- The email contains the current temperature and humidity readings.

## 🔄 Arduino and Python Communication

Arduino collects sensor data and sends it through serial communication.

Python receives this data using the PySerial library and processes it to perform monitoring and email notification tasks.

## 📂 Project Structure

- `Arduino_Flame_And_Temperature_Alarm/`
  - Arduino source code.
- `Visualcode_Flame_And_Temperature_Alarm/`
  - Python source code.

## 🌍 Applications

- Basic flame detection demonstrations.
- Environmental monitoring.
- Temperature and humidity monitoring.
- Embedded systems learning.
- Arduino and Python integration.

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

- Arduino programming.
- Sensor interfacing.
- Electronic circuit connections.
- Python programming.
- Serial communication.
- Email automation using Python.
- Hardware and software integration.

## 🚀 Future Improvements

- Wireless monitoring.
- Mobile-based notifications.
- Additional environmental sensors.
- Improved monitoring dashboard.

## 👩‍💻 Author

Developed as a hands-on electronics and programming project.

**Technologies:** Arduino | Python | Embedded Systems | Electronics

## 🔌 Circuit Connections

The hardware components are connected to Arduino UNO R4 Minima.

| Component | Arduino Pin |
|---|---|
| Flame Sensor | D8 |
| Buzzer | D4 |
| LED | D13 |
| Reset Button | D6 |
| DHT11 Data | D2 |
| I2C LCD | SDA and SCL |

## ⚠️ Limitations

- The system is an educational prototype.
- Sensor readings may vary depending on the environment.
- The email notification feature requires a working internet connection.
- This prototype is not a certified fire safety system.

## 🚀 Installation and Setup

1. Clone this repository.
2. Open the Arduino sketch in Arduino IDE.
3. Install the required Arduino libraries.
4. Upload the Arduino program.
5. Install Python and the required Python packages.
6. Configure the required Gmail environment variables.
7. Update the serial port according to your Arduino connection.
8. Run the Python program.

## 👩‍💻 Author

Kartika Abhijeet Lutade

B.Tech Student | AI & ML Enthusiast

Interested in Arduino, Python, IoT and Embedded Systems.

---

⭐ Thank you for visiting this repository!
