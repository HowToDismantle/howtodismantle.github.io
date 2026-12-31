---
layout: post
title: "RS485 explained and how it relates to Modbus RTU"
description: "RS485 explained: differential signals, two-wire bus wiring, termination and cable length, how RS485 relates to Modbus RTU and how Peakboard reads RS485 devices."
date: 2023-03-01 00:00:00 +0000
tags: modbus
read_more_links:
  - name: Modbus RTU explained
    url: /modbus/modbus-rtu/
  - name: Read Modbus registers step by step
    url: /modbus/read-modbus-registers/
  - name: Other Modbus topics
    url: /modbus/
faq:
  - q: Is Modbus 485 or 232?
    a: "Modbus RTU can run on both, but RS485 is by far the most common. RS232 connects exactly two devices over a few meters, while RS485 connects up to 32 devices on one bus over up to 1,200 meters. Modbus TCP uses neither and runs over Ethernet."
  - q: Is RS485 always Modbus?
    a: "No. RS485 only defines the electrical signals on the wires, not the messages. Modbus RTU is the most common protocol on RS485 in industry, but Profibus DP, BACnet MS/TP, DMX512 for stage lighting and many vendor protocols use RS485 as well. The device manual says which protocol a port speaks."
  - q: How many wires does RS485 need?
    a: "A two-wire RS485 bus, the usual form for Modbus RTU, needs one twisted pair for the data lines A and B plus a common ground wire, so three conductors in total. A four-wire variant with separate pairs for sending and receiving exists, but is rare with Modbus. If the devices are powered over the same cable, two more wires for the supply are added."
permalink: /modbus/rs485/
---
RS485 is an electrical standard for serial data transmission in which two wires carry the signal as a voltage difference, so up to 32 devices on one bus can communicate over distances of up to 1,200 meters; it defines only the wiring and the signals, and Modbus RTU is the most common protocol that runs on top of it.

**Key takeaways**

- RS485 transmits data as the voltage difference between two wires, A and B, which makes it robust against interference in industrial environments.
- A bus is wired as a line from device to device, with a 120 ohm terminating resistor at both ends and a common ground.
- RS485 is the physical layer and Modbus RTU the protocol; RS485 also carries other protocols, and Modbus RTU can also run on RS232.
- The Peakboard Box has no RS485 port, so RS485 devices are connected through a gateway from Modbus RTU to Modbus TCP.

## What is RS485?

RS485, officially TIA-485 or EIA-485, is a standard from 1983 for serial communication. It does not send a signal against ground like RS232, but as the difference between two wires. If wire B is more positive than wire A, the receiver reads one logical state; if A is more positive, it reads the other. Interference from motors, frequency drives or welding equipment affects both wires of a twisted pair equally, so the difference stays intact.

The most important properties at a glance:

| Property | Value |
|---|---|
| Signal | Differential, voltage difference between A and B |
| Topology | Bus, line from device to device |
| Devices per bus | 32 unit loads without repeater, more with low-load transceivers |
| Cable length | Up to 1,200 meters at low data rates |
| Data rate | Up to 10 Mbit/s over short distances, typically 9600 to 115200 baud with Modbus |
| Operation | Usually half duplex: only one device sends at a time |
| Cable | Twisted pair, shielded, characteristic impedance around 120 ohms |

## RS485 and Modbus RTU

RS485 and Modbus RTU are often mentioned in the same breath, but they work on different levels. RS485 defines how bits travel over the wires. Modbus RTU defines what these bits mean: unit ID, function code, data and checksum. Our article on [Modbus RTU](/modbus/modbus-rtu/) explains the protocol side.

The combination is popular because both fit well together: RS485 connects many devices on one cheap cable, and Modbus RTU addresses each device by its unit ID and makes sure only one device sends at a time. But neither depends on the other. RS485 also carries Profibus DP, BACnet MS/TP or DMX512, and Modbus RTU can also run on RS232 or, wrapped in Modbus TCP, on Ethernet.

## How to wire an RS485 bus for Modbus

![Wiring diagram of an RS485 bus with a gateway to Modbus TCP for Peakboard, three Modbus RTU devices and 120 ohm termination](/assets/2027-03-01/rs485-modbus-wiring-en.svg)

A few rules decide whether a bus works reliably:

1. **Line, not star:** the bus runs from device to device. Each device is connected with a short stub or, better, directly at its terminals. Star or ring wiring causes reflections and communication errors.
2. **Twisted pair:** A and B run in one twisted pair of a shielded cable. The shield is grounded at one point.
3. **Termination:** a 120 ohm resistor between A and B at both physical ends of the bus, not at every device. Many devices and gateways have a switchable terminating resistor built in.
4. **Common ground:** a third wire connects the reference potential (GND or COM) of all devices, so the voltage difference between the devices stays within limits.
5. **Biasing:** when no device sends, defined resting levels on A and B prevent random bits. Many gateways and masters provide this with built-in bias resistors.
6. **Same settings:** all devices use the same baud rate, parity and stop bits, and each has its own unit ID.

## A, B, plus and minus: the labeling problem

The labeling of the two data lines is not consistent. The standard calls them A and B, but vendors use A and B, D+ and D-, or plus and minus, and some swap the meaning. Our temperature sensor in the [Modbus RTU article](/modbus/modbus-rtu/) is labeled `A+` and `B-`, while other devices label A as the negative line.

In practice, this is less dramatic than it sounds: swapped data lines destroy nothing, the device simply does not answer. If a correctly configured device stays silent, swapping A and B at that device is the first thing to try.

## RS485 and RS232 compared

| | RS485 | RS232 |
|---|---|---|
| Signal | Differential between two wires | Single-ended against ground |
| Devices | Up to 32 on one bus | Exactly two |
| Cable length | Up to 1,200 meters | About 15 meters |
| Interference | Robust | Sensitive |
| Connector | Usually screw terminals | Usually 9-pin D-sub |
| Typical use | Field buses with sensors, meters and drives | Point-to-point connections, older devices, configuration ports |

## Connecting RS485 devices to Peakboard

The Peakboard Box has no RS485 port, and the Peakboard Designer connects Modbus devices with Modbus TCP over port 502. RS485 devices are therefore connected through a gateway from Modbus RTU to Modbus TCP:

1. The RS485 devices are wired to the RS485 terminals of the gateway as described above.
2. The serial side of the gateway is set to the baud rate, parity and stop bits of the devices.
3. The gateway is connected to the same network as the Peakboard Box.
4. In the Peakboard Designer, the Modbus data source gets the IP address of the gateway, port 502 and the unit ID of the device to read.

One gateway serves all devices on the same RS485 bus; each data source only differs in the unit ID. Our [Modbus RTU article](/modbus/modbus-rtu/) shows this setup with a real sensor and gateway, and [How to read Modbus registers step by step with Peakboard](/modbus/read-modbus-registers/) covers the data source in detail.

## More Modbus articles

The protocol on top of RS485 is explained in [Modbus RTU explained by reading a sensor from scratch](/modbus/modbus-rtu/). All Modbus articles are collected on our [Modbus](/modbus/) page, and the Modbus data source itself is described on the [Peakboard Modbus page](https://www.peakboard.com/en/data-connection/modbus).
