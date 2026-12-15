---
layout: post
title: "Modbus RTU explained by reading a sensor from scratch"
description: "Modbus RTU explained with a real RS485 sensor: input registers, unit ID and a gateway to Modbus TCP, so Peakboard reads temperature and humidity without code."
date: 2024-04-24 12:00:00 +0200
tags: modbus hardware
image: /assets/2024-04-24/title.png
read_more_links:
  - name: Other Modbus topics
    url: /modbus/
  - name: Temperature and Humidity Transmitter
    url: https://www.amazon.de/dp/B09FPSHXD5?psc=1&ref=ppx_yo2ov_dt_b_product_details
  - name: TCP Gateway Serial to Ethernet Converter
    url: https://www.amazon.de/dp/B0BR4RX4CX?psc=1&ref=ppx_yo2ov_dt_b_product_details
downloads:
  - name: ModbusHumidityAndTemperature.pbmx
    url: /assets/2024-04-24/ModbusHumidityAndTemperature.pbmx
faq:
  - q: Is Modbus RTU still used?
    a: "Yes. Modbus RTU is still one of the most common protocols for sensors, energy meters, frequency converters and other field devices, because it is simple, open and runs on a cheap two-wire RS485 bus. In new installations, the devices are often connected to the network through a gateway that translates Modbus RTU to Modbus TCP."
  - q: Is Modbus RTU the same as RS-485?
    a: "No. Modbus RTU is the protocol that defines the messages, and RS-485 is the electrical interface that carries them over two wires. Modbus RTU usually runs on RS-485, but it can also run on RS-232, and RS-485 is used by many other protocols such as Profibus DP or DMX."
  - q: What is the difference between Modbus RTU and Modbus ASCII?
    a: "Both are serial variants of Modbus with the same function codes and registers. Modbus RTU sends compact binary frames with a CRC check and separates messages by pauses on the line. Modbus ASCII sends every byte as two readable hexadecimal characters, starts each message with a colon, ends it with carriage return and line feed and uses an LRC check, so the messages are about twice as long. Today, Modbus RTU is by far the more common variant."
redirect_from:
  - /Modbus-Madness-How-to-address-a-modbus-RTU-sensor-from-scratch.html
permalink: /modbus/modbus-rtu/
---
Modbus RTU is the serial variant of the Modbus protocol: devices on an RS485 bus exchange compact binary frames, and each request addresses one device by its unit ID. In this article, we connect a Modbus RTU temperature and humidity sensor to Peakboard through a gateway from Modbus RTU to Modbus TCP and read its input registers with the Modbus data source, without any script.

**Key takeaways**

- Modbus RTU sends binary frames with the unit ID, a function code, the data and a CRC checksum over a serial line, usually RS485.
- All devices on one bus share the same wires and the same serial settings, such as 9600 or 19200 baud, and each has its own unit ID between 1 and 247.
- Measured values of a sensor are usually input registers, read with function code 4, and the device documentation says which register holds which value.
- Peakboard reads Modbus TCP, so an RS485 device is connected through a gateway, and the data source only needs the IP address of the gateway and the unit ID of the sensor.

## How Modbus RTU works

Modbus RTU follows a strict request and response pattern. One device, the client (formerly called master), for example a PLC or a gateway, sends a request to the bus. Every request carries the **unit ID** (also called slave ID) of one device, a number between 1 and 247. Only the device with this ID answers; all others ignore the message.

A Modbus RTU frame consists of four parts:

| Part | Size | Content |
|---|---|---|
| Unit ID | 1 byte | Address of the device on the bus |
| Function code | 1 byte | What to do, for example `0x04` for reading input registers |
| Data | 0 to 252 bytes | Start address and number of registers in the request, the values in the response |
| CRC | 2 bytes | Checksum that detects transmission errors |

There is no start or end character. A frame ends when the line has been silent for at least 3.5 character times. That is why RTU is compact and fast, and also why every device on the bus must use exactly the same serial settings.

Every Modbus device organizes its data in four tables:

| Data table | Access | Size | Typical content |
|---|---|---|---|
| Coils | Read and write | 1 bit | Switching outputs, such as a relay |
| Discrete inputs | Read only | 1 bit | Digital inputs, such as a limit switch |
| Input registers | Read only | 16 bits | Measured values, such as a temperature |
| Holding registers | Read and write | 16 bits | Setpoints and configuration values |

Our sensor delivers measured values, so we read input registers.

## Modbus RTU and RS485

Modbus RTU defines the messages, and RS485 is the electrical interface that usually carries them. RS485 transmits the signal as a voltage difference between two wires, called A and B (sometimes D+ and D-), which makes it robust against interference over long distances. A bus can be up to 1,200 meters long and connects up to 32 devices without a repeater. Both ends of the bus are terminated with a 120 ohm resistor, and a common ground wire between the devices is recommended.

Our sensor shows exactly this on its label: `B-` and `A+` for RS485 and two terminals for the power supply.

## Baud rate and serial settings

Before the first request works, all devices on the bus need the same serial settings:

| Setting | Common values | Note |
|---|---|---|
| Baud rate | 9600 or 19200 | 19200 is the default of the Modbus specification, 9600 is very common in sensors |
| Data bits | 8 | Always 8 for Modbus RTU |
| Parity | Even, none or odd | The specification defaults to even, many devices ship with none |
| Stop bits | 1 or 2 | 1 with parity, 2 without parity according to the specification |

A wrong baud rate or parity does not produce an error message. The device simply does not answer, so these settings are the first thing to check when a Modbus RTU device stays silent. The values the device ships with are in its documentation.

## Modbus RTU, Modbus ASCII and Modbus TCP compared

| | Modbus RTU | Modbus ASCII | Modbus TCP |
|---|---|---|---|
| Transport | Serial, usually RS485 | Serial | Ethernet, TCP port 502 |
| Encoding | Binary | Readable hexadecimal characters | Binary |
| Error check | CRC-16 | LRC | Left to TCP/IP |
| Device address | Unit ID 1 to 247 | Unit ID 1 to 247 | IP address plus unit ID |
| Typical use | Sensors, meters, drives | Rare, older devices | PLCs, I/O modules, gateways |

Function codes and registers are the same in all three variants. A gateway can therefore translate between Modbus RTU and Modbus TCP without changing the meaning of a request.

## The hardware: sensor and gateway

For our example, we use a temperature and humidity transmitter of the type XY-MD02. Besides the two power lines, it has the two RS485 communication lines.

![Modbus RTU temperature and humidity sensor XY-MD02 with RS485 terminals A+ and B- on a DIN rail, read by Peakboard](/assets/2024-04-24/010.jpeg)

Peakboard works with Modbus TCP over the regular network and has no serial port for RS485. That is why we need a second piece of hardware: a gateway that translates Modbus RTU on the serial side to Modbus TCP on the Ethernet side. We use a USR-TCP232-410s, which offers RS232 and RS485 on one side and Ethernet on the other.

The protocol stays the same; the gateway only changes the transport. Its serial side has to match the sensor's settings, and the gateway works in the mode that converts Modbus TCP to Modbus RTU. One gateway serves all devices on the same RS485 bus, each with its own unit ID.

![Serial device server USR-TCP232-410s as Modbus RTU to Modbus TCP gateway with RS485 and Ethernet connected for Peakboard](/assets/2024-04-24/020.jpeg)

The sensor is connected to the RS485 terminals of the gateway, and the gateway is in the same network as the Peakboard Box and the Peakboard Designer.

## Configure the Modbus data source in Peakboard

In the Peakboard Designer, we add a Modbus data source and fill in these fields:

1. **Server (Slave):** the IP address of the gateway, in our case `192.168.20.80`.
2. **Port:** `502`, the standard port for Modbus TCP.
3. **Unit ID:** the bus address of the sensor, in our case `1`.
4. **Function code:** `Read input registers (0x04)`, because temperature and humidity are input registers.
5. **Start address** and **Number of datapoints:** `1` and `2`, because the sensor's documentation lists temperature at input register address 1 and humidity at address 2.

If everything is right, the preview on the right shows the values at once. The sensor reports the temperature in tenths of a degree and the humidity in tenths of a percent, so `219` means 21.9 °C.

![Peakboard Modbus data source with gateway IP, port 502, unit ID 1, function code 0x04 and two input registers in the preview](/assets/2024-04-24/030.png)

To show the values correctly, no script is needed. We use the standard number format of the text control: a multiplier of `0.1`, one decimal digit and the unit as suffix.

![Peakboard custom number format with multiplier 0.1, one decimal digit and the suffix °C for the Modbus temperature value](/assets/2024-04-24/040.png)

## Result and conclusion

Reading a Modbus RTU sensor is not difficult once the hardware side is clear: the right wiring of A and B, matching serial settings on sensor and gateway, and the unit ID of the sensor. The one thing there is no way around is the sensor's documentation. Modbus does not define which register holds which value or in which unit, so every vendor has its own register map.

![Peakboard dashboard with temperature and humidity of the Modbus RTU sensor, read via the gateway and formatted without code](/assets/2024-04-24/050.png)

## More Modbus articles

A Modbus TCP device that needs no gateway, with discrete inputs and relay coils, is shown in our article on the [Synergy Logic SLM-MX bus coupler](/hardware/io-modules/synergy-logic-slm-mx/), and our [guide to I/O devices](/hardware/io-modules/io-devices-guide/) compares Modbus with the other ways to connect inputs and outputs. Registers, function codes and the differences between RTU and TCP are collected on our [Modbus](/modbus/) page, and the Modbus data source itself is described on the [Peakboard Modbus page](https://www.peakboard.com/en/data-connection/modbus).
