

\# IoT Vehicle Tracking \& Theft Prevention System



\## Project Overview



The IoT Vehicle Tracking \& Theft Prevention System is a simulation-based solution designed to monitor vehicle movement, detect unauthorized activity, track vehicle location, and generate security alerts in real time.



The project integrates Wokwi, MQTT, Node-RED, Docker, and an interactive web dashboard to demonstrate an IoT-based vehicle security and monitoring system.



\## Objectives



\- Monitor vehicle location and movement in real time.

\- Detect unauthorized movement of a locked vehicle.

\- Implement geofencing for vehicle security.

\- Monitor vehicle speed, trip distance, and idle time.

\- Generate theft and geofence alerts.

\- Record vehicle movement history and export route data.



\## Key Features



\- Real-time vehicle tracking dashboard

\- Simulated GPS location monitoring

\- Vehicle speed and distance monitoring

\- 200-meter geofence boundary

\- Unauthorized movement detection

\- Theft prevention alerts

\- Simulated vehicle lock and unlock controls

\- Vehicle movement and stop simulation

\- Route history visualization

\- Event logging

\- CSV data export

\- MQTT-based communication



\## Technologies Used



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

| CSV | Route history and data export |

| Git and GitHub | Version control and documentation |



\## System Architecture



```text

Vehicle Simulation / Wokwi

&#x20;           |

&#x20;           v

&#x20;      MQTT Broker

&#x20;    Eclipse Mosquitto

&#x20;           |

&#x20;           v

&#x20;        Node-RED

&#x20;           |

&#x20;           v

&#x20;  Vehicle Tracking Dashboard

&#x20;           |

&#x20;           v

&#x20;Monitoring, Alerts and Route History

```



\## MQTT Communication



| MQTT Topic | Purpose |

|---|---|

| vehicle/control | Vehicle control commands |

| vehicle/data | Location, speed and trip data |

| vehicle/status | Lock status and security alerts |



\## Project Structure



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



\## Installation and Execution



\### Prerequisites



\- Docker Desktop

\- Windows operating system for batch scripts

\- Web browser

\- Wokwi account for microcontroller simulation

\- Git (optional, for cloning the repository)



\### Step 1: Clone the Repository



```bash

git clone https://github.com/jatingujju/IoT-Vehicle-Tracking-System.git

cd IoT-Vehicle-Tracking-System

```



\### Step 2: Start Docker Desktop



Open Docker Desktop and wait until the Docker Engine is running.



\### Step 3: Start the MQTT Services



Run the following file:



```cmd

Start-MQTT.bat

```



This starts the MQTT broker and Node-RED services.



\### Step 4: Open the Dashboard



Open the following URL in your browser:



http://127.0.0.1:1882/vehicle



\### Step 5: Test the System



1\. Start vehicle movement.

2\. Observe speed, location and trip distance.

3\. Stop the vehicle.

4\. Return to the base location.

5\. Arm the simulated vehicle lock.

6\. Activate the theft simulation.

7\. Observe theft and geofence alerts.

8\. Stop and unlock the vehicle.

9\. Return the vehicle to the base location.

10\. Export the route history as a CSV file.



\### Step 6: Stop the Services



Run:



```cmd

Stop-MQTT.bat

```



\## Geofencing and Theft Detection



The system implements a virtual geofence with a radius of 200 meters around the base location.



When the simulated vehicle moves outside the permitted boundary, the system generates a geofence warning.



When unauthorized movement occurs while the vehicle is locked, the system generates a theft warning.



The dashboard displays the vehicle position, security status, and associated alerts.



\## Project Screenshots



\### 1. Vehicle Movement Monitoring



!\[Vehicle Movement](Evidence/01-Movement.png)



\### 2. Theft and Geofence Alerts



!\[Security Alerts](Evidence/02-Both-alerts.png)



\### 3. Vehicle Stopped



!\[Vehicle Stopped](Evidence/03-Stopped.png)



\### 4. Vehicle Return to Base



!\[Return to Base](Evidence/04-Return.png)



\### 5. Node-RED Integration



!\[Node-RED](Evidence/05-Node-RED.png)



\### 6. MQTT Communication



!\[MQTT Communication](Evidence/Previous-MQTT.png)



\## Testing and Validation



The project was tested in a simulated environment for the following scenarios:



\- Vehicle movement and stopping

\- Speed and distance monitoring

\- Vehicle lock and unlock operation

\- Unauthorized movement detection

\- Geofence boundary violation

\- Theft and geofence warning generation

\- Return-to-base operation

\- MQTT communication

\- Dashboard monitoring

\- Route data recording



Additional testing evidence is available in the Evidence folder and Test-results.txt file.



\## Project Documentation



\- \[Detailed Project Report](Vehicle-Tracking-Report.pdf)

\- \[Technical Report](REPORT.md)

\- \[Getting Started Guide](START-HERE.txt)

\- \[Test Results](Test-results.txt)

\- \[Project Evidence](Evidence/)

\- \[Wokwi Simulation Files](Wokwi/)



\## Applications



\- Vehicle security systems

\- Fleet management

\- Logistics and transportation

\- Smart parking systems

\- Personal vehicle monitoring

\- IoT-based asset tracking



\## Future Enhancements



\- Physical GPS and ESP32 hardware integration

\- GSM and cellular communication

\- SMS and mobile push notifications

\- Cloud-based vehicle tracking

\- Mobile application integration

\- Secure remote vehicle control

\- AI-based anomaly detection



\## Project Scope



This project is a laptop-based IoT simulation and proof of concept. Physical GPS hardware, real vehicle immobilization, cellular communication, and external notification services have not been validated as part of this implementation.



\## Conclusion



The IoT Vehicle Tracking \& Theft Prevention System demonstrates how IoT technologies can be integrated to monitor vehicle movement, detect unauthorized activity, and provide real-time security alerts through an interactive dashboard.



The project combines embedded systems simulation, MQTT communication, data processing, visualization, and containerized deployment.



\## Author



\*\*Jatin Sunil Gujarathi\*\*



\- B.Tech Mechanical Engineering

\- IoT, Artificial Intelligence and Data Analytics Enthusiast

\- GitHub: https://github.com/jatingujju

\- LinkedIn: https://www.linkedin.com/in/jatin-gujarathi



\---



Developed as part of an IoT project assignment.



