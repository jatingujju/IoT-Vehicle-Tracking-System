# IoT vehicle tracking and theft prevention

Jatin Sunil Gujarathi • Laptop prototype

## Objective

Detect unexpected movement while a vehicle is locked and flag exits from a 200 m zone. Use synthetic coordinates so that the demonstration can run without a GPS receiver or any vehicle connection.

## Architecture

The browser displays a custom dashboard. In MQTT mode, Node-RED validates commands on POST /command and publishes them on vehicle/control. A virtual device advances once per second and publishes position on vehicle/data and lock and alert state on vehicle/status. Node-RED caches telemetry for GET /position. The simulation uses a broker isolated on the Docker network. The standalone page runs the same state logic in the browser.

## Measurements

The simulated base is at 12.9716 N, 77.5946 E. The schematic shows a 485 m route. Each tick represents one simulated second. Moving speed is 54 km/h. Trip distance accumulates segment lengths, while radial distance uses the haversine formula with a 6,371 km spherical Earth radius. Trip average includes idle time. An idle tick adds one second without movement. The distance from the base can be smaller than the total distance driven because the route turns.

## Findings

In the local MQTT trial, a locked tow generated a movement alert. An independent warning appeared after the marker exceeded the boundary. The standalone test returned to the origin after 970 m of round-trip travel. The history stores up to 600 samples, including command events. Time, speed, distance and zone filters apply to the downloadable CSV.

## Limitations and scope

The map is a local schematic. The demonstration uses in-app warnings and optional local SQLite storage in place of cloud mapping, hosted storage or outbound SMS and email. The ESP32 exercise is a separate simulation with LEDs. There is no real ignition control, physical GPS accuracy test, battery validation or field installation. These remain unverified if the assignment requires hardware.

## Review of the generated draft

The original HTML referenced a missing JavaScript file and used a Node.js import in browser code. Its Python relay example required Raspberry Pi GPIO. The earlier point-to-point test used raw degrees. This version uses metres, avoids third-party broker credentials and supplies a working dashboard and an importable Node-RED flow.

## References

- Supplied project brief, steps 1–10, included as brief.txt.
- [Node-RED Docker guide](https://nodered.org/docs/getting-started/docker)
- [Wokwi ESP32](https://docs.wokwi.com/guides/esp32)
