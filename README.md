# Smart Fridge

This repository contains the implementation of a **smart fridge proof of concept**, developed as part of a university project focused on **distributed systems** and **IoT (Internet of Things)**.

The objective of the project is to automate and simplify food inventory management using connected sensors, distributed messaging, and a web interface, while exploring concepts such as fault tolerance, scalability, and self-diagnostics.

---

## Project Overview

The system monitors the state of a refrigerator by:

- Tracking temperature measurements
- Detecting door opening and closing events
- Managing a food inventory with expiration dates
- Identifying expired or at-risk items
- Automatically diagnosing inactive sensors

Users interact with the system through a web interface that displays:

- Current and historical temperature data
- The list of stored food items
- Visual indicators for expired ingredients

---

## Architecture Summary

The system follows a layered architecture composed of loosely coupled services that communicate through messaging systems.

### Main Components

- **Raspberry Pi**
  - Collects temperature data (simulated)
  - Detects door open/close events
  - Publishes events via MQTT
- **OpenHAB**
  - Acts as middleware for orchestrating sensors, rules, and UI elements
  - Defines Things, Items, Rules, and Sitemaps
  - Consumes MQTT messages and updates system state
- **Messaging Service**
  - Bridges MQTT events to Kafka
  - Triggers inventory updates on door events
  - Simulates barcode image ingestion
- **Backend API**
  - Manages inventory, diagnostics, sensors, and ingredient definitions
  - Persists data in MongoDB
  - Exposes REST endpoints for other services and the web application
- **Diagnostics Service**
  - Periodically checks for inactive sensors
  - Stores diagnostic results in MongoDB
- **Web Application**
  - Displays inventory and temperature data
  - Communicates exclusively with the backend API
- **Data Infrastructure**
  - Kafka for event streaming
  - MongoDB for persistence
  - Zookeeper for Kafka coordination
  - Kafka Connect for Kafka-MongoDB integration

---

## Communication Flow

- Sensors publish data to MQTT (Mosquitto)
- MQTT messages are forwarded to Kafka
- Kafka streams are persisted to MongoDB
- Services interact through REST APIs
- The web application consumes data from the API

---

## Autonomic Computing Aspects

The project explores two autonomic properties.

### Auto-Diagnostic

A Dagster job runs periodically to detect inactive sensors by analyzing message timestamps. Detected issues are recorded in MongoDB for inspection.

### Auto-Configuration (Conceptual)

A conceptual model adjusts food expiration dates based on temperature violations over time. This feature is partially implemented and discussed as a future improvement.

---

## Hardware Used

The following image shows the physical components used for the project setup :

![alt text](image-1.png)

The hardware includes:

- Raspberry Pi 4
- Z-Wave USB Z-Stick (Aeotec Gen 5)
- Z-Wave door sensor
- Raspberry Pi Camera (Not fully integrated in the final implementation)
- Power supply, cables, and mounting accessories

## Documentation

The full project report is available here:
**[Project Report (PDF)](IFT605-Projet-V1.pdf)**

> Note: The report is currently available **in French only**.

---

## Repository Structure

```text
.
├── openhab-4.2.3/
│   ├── conf/
│   │   ├── things/
│   │   ├── items/
│   │   ├── rules/
│   │   └── sitemaps/
│   ├── start.sh
│   ├── start.bat
│   └── LICENSE.TXT
├── nuxt-app/            # Web interface
├── python/              # Backend, messaging, diagnostics services
├── IFT605-Projet-V1.pdf
└── README.md
```
