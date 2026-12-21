
# IoT Vehicle Tracking & Theft Prevention System

## Project Overview

The IoT Vehicle Tracking & Theft Prevention System is a simulation-based solution designed to monitor vehicle movement, detect unauthorized activity, track vehicle location, and generate security alerts in real time.

The project integrates Wokwi, MQTT, Node-RED, Docker, and an interactive web dashboard to demonstrate an IoT-based vehicle security and monitoring system.

![Vehicle Tracking Dashboard](Evidence/01-Movement.png)

## Objectives

- Monitor vehicle location and movement in real time.
- Detect unauthorized movement of a locked vehicle.
- Implement geofencing for vehicle security.
- Monitor vehicle speed and trip distance.
- Generate theft and geofence alerts.
- Record vehicle movement history.

## Key Features

- Real-time vehicle tracking dashboard
- Simulated GPS location monitoring
- Vehicle speed and distance monitoring
- Virtual geofence boundary
- Unauthorized movement detection
- Theft prevention alerts
- Simulated vehicle lock and unlock controls
- Vehicle movement and stop simulation
- Route history visualization
- Event logging
- CSV data recording
- MQTT-based communication

## Technologies Used

| Technology | Purpose |
|---|---|
| Wokwi | IoT hardware simulation |
| Arduino/C++ | Microcontroller programming |
| MQTT | IoT data communication |
| Eclipse Mosquitto | MQTT message broker |
| Node-RED | Data processing and integration |
| Docker | Containerized deployment |
| HTML, CSS, JavaScript | Interactive dashboard |
| Python | Supporting integrations and data recording |
| JSON | Configuration and data exchange |
| CSV | Route history and data recording |
| Git and GitHub | Version control and documentation |

## System Architecture

```mermaid
graph TD
    A[Vehicle Simulation - Wokwi] --> B[MQTT Broker - Mosquitto]
    B --> C[Node-RED]
    C --> D[Vehicle Tracking Dashboard]
    D --> E[Vehicle Monitoring]
    D --> F[Security Alerts]
    D --> G[Route History]
```

## MQTT Communication

The system uses MQTT communication to exchange simulated vehicle telemetry, control commands, and security information.

The Eclipse Mosquitto broker handles communication between the simulation and Node-RED services.

The MQTT configuration is available in the mosquitto.conf, flows.json and Wokwi source files.

## Project Structure

```text
IoT-Vehicle-Tracking-System/
|
|-- Evidence/
|-- Wokwi/
|   |-- diagram.json
|   |-- sketch.ino
|
|-- dashboard.html
|-- compose.yaml
|-- flows.json
|-- mosquitto.conf
|-- integrations.py
|-- record.py
|-- Start-MQTT.bat
|-- Stop-MQTT.bat
|-- START-HERE.txt
|-- Optional-services.txt
|-- Test-results.txt
|-- REPORT.md
|-- Vehicle-Tracking-Report.pdf
|-- brief.txt
|-- README.md
```

## Installation and Execution

### Prerequisites

- Docker Desktop
- Windows operating system
- Web browser
- Wokwi for microcontroller simulation
- Git for cloning the repository

### Step 1: Clone the Repository

```bash
git clone https://github.com/jatingujju/IoT-Vehicle-Tracking-System.git
cd IoT-Vehicle-Tracking-System
```

### Step 2: Start Docker Desktop

Open Docker Desktop and wait until the Docker Engine is running.

### Step 3: Start MQTT Services

Run the following command:

```cmd
Start-MQTT.bat
```

This starts the MQTT broker and Node-RED services.

### Step 4: Open the Dashboard

Open the following URL in your browser:

http://127.0.0.1:1882/vehicle

### Step 5: Test the System

1. Start vehicle movement.
2. Observe speed, location and trip distance.
3. Stop the vehicle.
4. Return to the base location.
5. Arm the simulated vehicle lock.
6. Simulate unauthorized vehicle movement.
7. Observe theft and geofence alerts.
8. Stop and unlock the vehicle.
9. Return the vehicle to the base location.
10. Review recorded route history.

### Step 6: Stop the Services

```cmd
Stop-MQTT.bat
```

## Geofencing and Theft Detection

The system implements a virtual geofence around the vehicle's base location.

When the simulated vehicle moves outside the permitted boundary, the system generates a geofence warning.

When unauthorized movement occurs while the vehicle is locked, the system generates a theft warning.

The dashboard displays vehicle position, security status and associated alerts.

## Project Screenshots

### 1. Vehicle Movement Monitoring

The dashboard displays simulated vehicle movement, location and telemetry.

![Vehicle Movement](Evidence/01-Movement.png)

### 2. Theft and Geofence Alerts

The dashboard demonstrates security warnings during unauthorized movement and geofence violations.

![Theft and Geofence Alerts](Evidence/02-Both-alerts.png)

### 3. Vehicle Stopped

The dashboard displays the vehicle in a stationary condition.

![Vehicle Stopped](Evidence/03-Stopped.png)

### 4. Vehicle Return to Base

The simulation demonstrates the vehicle returning to its base location.

![Return to Base](Evidence/04-Return.png)

### 5. Node-RED Integration

Node-RED manages IoT communication and data processing.

![Node-RED Integration](Evidence/05-Node-RED.png)

### 6. MQTT Communication

MQTT enables communication between the components of the IoT system.

![MQTT Communication](Evidence/Previous-MQTT.png)

## Additional Testing Evidence

### Vehicle Armed

![Vehicle Armed](Evidence/User-armed.webp)

### Geofence Detection

![Geofence Detection](Evidence/User-geofence.webp)

### Vehicle Inside Boundary

![Vehicle Inside Boundary](Evidence/User-inside.webp)

### Theft Event Log

![Theft Event Log](Evidence/User-theft-log.webp)

### Final Dashboard Output

![Final Dashboard](Evidence/User-final.webp)

## Testing and Validation

The project includes simulation evidence for the following scenarios:

| Test Scenario | Evidence |
|---|---|
| Vehicle movement | Available |
| Vehicle stopping | Available |
| Vehicle arming | Available |
| Theft detection | Available |
| Geofence violation | Available |
| Return to base | Available |
| MQTT communication | Available |
| Node-RED integration | Available |
| Route data recording | Available |

Detailed testing information is provided in the Test-results.txt file and Evidence folder.

## Project Documentation

- [Detailed Project Report](Vehicle-Tracking-Report.pdf)
- [Technical Report](REPORT.md)
- [Getting Started Guide](START-HERE.txt)
- [Test Results](Test-results.txt)
- [Project Evidence](Evidence/)
- [Wokwi Simulation Files](Wokwi/)
- [Recorded Route Data](Evidence/Test-route.csv)
- [Host Test Data](Evidence/Sketch-host-test.jsonl)

## Applications

- Vehicle security systems
- Fleet management
- Logistics and transportation
- Smart parking systems
- Personal vehicle monitoring
- IoT-based asset tracking

## Future Enhancements

- Physical GPS and ESP32 hardware integration
- GSM and cellular communication
- SMS and mobile push notifications
- Cloud-based vehicle tracking
- Mobile application integration
- Secure remote vehicle control
- AI-based anomaly detection

## Project Scope

This project is a laptop-based IoT simulation and proof of concept.

Physical GPS hardware, real vehicle immobilization, cellular communication and external notification services have not been validated as part of this implementation.

## Conclusion

The IoT Vehicle Tracking & Theft Prevention System demonstrates how IoT technologies can be integrated to monitor vehicle movement, detect unauthorized activity, and provide real-time security alerts through an interactive dashboard.

The project combines embedded systems simulation, MQTT communication, data processing, visualization and containerized deployment.

## Author

**Jatin Sunil Gujarathi**

B.Tech Mechanical Engineering

IoT, Artificial Intelligence and Data Analytics Enthusiast

- [GitHub Profile](https://github.com/jatingujju)
- [LinkedIn Profile](https://www.linkedin.com/in/jatin-gujarathi)

---

Developed as part of an IoT project assignment.
