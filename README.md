# Rideau Canal Sensor Simulation

## Overview

This project simulates three IoT sensors monitoring sections of the Rideau Canal Skateway:

- Dow's Lake
- Fifth Avenue
- NAC

The script generates simulated readings for:

- Ice thickness in centimetres
- Surface temperature in degrees Celsius
- Snow accumulation in centimetres
- External temperature in degrees Celsius

The values are generated every 10 seconds and sent to an Azure IoT Hub as JSON messages. The simulator prints each reading locally before sending it.

## Technologies Used

- Python
- Azure IoT Device SDK for Python
- `python-dotenv`
- Azure IoT Hub

## Prerequisites

- Python 3.10 or later
- `pip`
- An Azure account with an IoT Hub
- One IoT device registration for each canal location:
  - `dows-lake`
  - `fifth-avenue`
  - `nac`

## Installation

From the repository directory, create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Azure IoT Hub Configuration

1. Open the Azure Portal and create or select an IoT Hub.
2. Open **IoT devices** from the IoT Hub menu.
3. Add and register three devices:
   - `dows-lake`
   - `fifth-avenue`
   - `nac`
4. Open each registered device and copy its primary connection string.

Create a local environment file:

```bash
cp .env.example .env
```

Then replace the placeholders in `.env`:

```dotenv
DOWS_LAKE_CONNECTION_STRING="HostName=<hub>.azure-devices.net;DeviceId=dows-lake;SharedAccessKey=<key>"
FIFTH_AVENUE_CONNECTION_STRING="HostName=<hub>.azure-devices.net;DeviceId=fifth-avenue;SharedAccessKey=<key>"
NAC_CONNECTION_STRING="HostName=<hub>.azure-devices.net;DeviceId=nac;SharedAccessKey=<key>"
```

The `.env` file is ignored by Git and must not be committed.

## Usage

Activate the virtual environment if it is not already active:

```bash
source .venv/bin/activate
```

Start the simulator:

```bash
python3 sensor_simulation.py
```

The script:

1. Creates one Azure IoT Device client for each location.
2. Generates a reading for every location.
3. Prints the reading as JSON.
4. Sends the reading to its Azure IoT device.
5. Waits 10 seconds and repeats.

To stop the simulator, press `Ctrl+C`.

## Code Structure

- `sensor_simulation.py`
  - Loads connection strings from `.env`
  - Defines baseline values for each location
  - Generates slightly varied readings
  - Serializes readings as JSON
  - Sends messages through the Azure IoT Device SDK
- `requirements.txt`
  - Lists the required Python packages
- `.env.example`
  - Shows the required environment variable names
- `.gitignore`
  - Keeps virtual environments and environment files out of Git

## Key Functions

### `generate_reading(location)`

Creates one JSON-ready reading dictionary. It adds small random variations to the location's baseline values and includes an ISO 8601 UTC timestamp.

Ice and snow values are prevented from falling below zero centimetres.

### `send_message(client, reading)`

Connects the Azure IoT device client, wraps the reading in an Azure IoT Hub `Message`, sets JSON content metadata, sends the message, and disconnects.

### `main()`

Creates the three device clients and continuously generates and sends readings once every 10 seconds.

## Sensor Data Format

Each message uses the following JSON schema:

| Field | Type | Description |
|---|---|---|
| `timestamp` | string | UTC ISO 8601 timestamp |
| `location` | string | Sensor location |
| `ice_thickness_cm` | number | Ice thickness in centimetres |
| `surface_temperature_c` | number | Ice surface temperature in degrees Celsius |
| `snow_accumulation_cm` | number | Snow accumulation in centimetres |
| `external_temperature_c` | number | External air temperature in degrees Celsius |

Example output:

```json
{
  "timestamp": "2026-12-12T14:30:00.123456Z",
  "location": "Dow's Lake",
  "ice_thickness_cm": 32.3,
  "surface_temperature_c": -4.1,
  "snow_accumulation_cm": 8.1,
  "external_temperature_c": -6.2
}
```

## Message Frequency

One message is generated for each of the three locations every 10 seconds. This produces approximately:

- 3 messages per 10-second cycle
- 18 messages per minute
- 1,080 messages per hour

## Troubleshooting

### `ModuleNotFoundError`

Make sure the virtual environment is active and dependencies are installed:

```bash
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

### `Connection refused`, timeout, or authentication error

- Confirm that the IoT Hub connection strings are correct.
- Verify that each device exists in IoT Hub.
- Confirm that `DeviceId` in the connection string matches the registered device ID.
- Check that the computer has internet access and Azure can reach the device.
- Do not share or commit connection strings.

### No messages appear in IoT Hub

- Confirm that the simulator is still running.
- Verify that IoT Hub metrics show received messages.
- Check that the correct IoT Hub is receiving messages.
- Review the Azure IoT Hub message routing configuration.

### `.env` values are not detected

- Keep the file named `.env` in the repository root.
- Do not put it inside `.venv`.
- Restart the script after changing `.env`.
- Confirm variable names match the names in `.env.example`.

## AI Tools Used

- **Tool:** GitHub Copilot
- **Purpose:** Code generation, debugging, documentation, and Azure IoT/Stream Analytics assistance
- **Extent:** AI assistance was used to help design the simulator structure, write the Python implementation and documentation, and explain Azure configuration and troubleshooting. The implementation was reviewed and tested within this repository.
