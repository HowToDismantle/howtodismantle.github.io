---
title: Modbus
heading: What is Modbus and how to use it with Peakboard
seo_title: What is Modbus and how to use it with Peakboard
description: "What is Modbus? The protocol, its variants RTU and TCP, registers and function codes explained, and how Peakboard reads and writes Modbus devices."
category: modbus
layout: category
hub: true
weight: 1280
icon: fa-sitemap
permalink: /modbus/
faq:
  - q: What are the two types of Modbus?
    a: "The two common types are Modbus RTU and Modbus TCP. Modbus RTU sends compact binary frames over a serial line, usually RS485. Modbus TCP wraps the same requests in TCP/IP packets and runs over Ethernet on port 502. A third, rarely used serial variant is Modbus ASCII, which encodes each byte as readable characters."
  - q: Is Modbus still relevant today?
    a: "Yes. Modbus is open, royalty-free and simple to implement, so energy meters, sensors, inverters, frequency converters, I/O modules and PLCs still ship with it. It has no built-in security and no data semantics, which is why newer plants often add OPC UA or MQTT, but Modbus remains the smallest common denominator on the shop floor."
  - q: What is Modbus used for?
    a: "Modbus is used to read measured values and states from field devices and to write setpoints and switching commands back to them. Typical examples are reading power and energy from a meter, temperature and humidity from a sensor or the inputs of an I/O module, and switching a relay or setting an analog output."
---
Modbus is an open communication protocol for industrial devices, published by Modicon (today Schneider Electric) in 1979, in which a client asks a server for the values in numbered registers and the server answers. It runs over serial lines as Modbus RTU and over Ethernet as Modbus TCP, and Peakboard reads and writes Modbus TCP devices directly, with no extra software in between.

**Key takeaways**

- Modbus follows a simple request and response pattern: the client (formerly master) asks, the server (formerly slave) answers.
- Every Modbus device exposes four data tables: coils, discrete inputs, input registers and holding registers.
- Modbus RTU runs over RS485, Modbus TCP over Ethernet on port 502; a gateway translates between them.
- Peakboard reads Modbus TCP with its Modbus data source and writes coils and registers from Lua scripts.

## How does Modbus work?

A Modbus exchange always starts on the client side. The client, for example a PLC, an HMI or a Peakboard Box, sends a request that names the device, a function code and an address range. The server, for example a sensor or an energy meter, carries out the request and sends back the values or a confirmation. A server never speaks on its own; if nobody asks, it stays silent.

On a serial bus, several devices share the same two wires, so each request carries the **unit ID** (also called slave ID) of the device it is meant for, a number between 1 and 247. On Modbus TCP, the IP address finds the device, and the unit ID only matters when a gateway forwards the request to a serial bus behind it.

If a device cannot answer a request, it returns an **exception code** instead of data. Code `0x02` (illegal data address), for example, means the register does not exist on this device. Our article on the [Synergy Logic SLM-MX](/I-O-Lets-Go-Synergy-Logic-SLM-MX.html) shows how helpful these codes are when a device seems to be dead.

## Modbus registers and addresses

Modbus organizes all data of a device in four tables. Each table has its own address space, and the function code of a request decides which table is read or written.

| Table | Size | Access | Typical content | Display address |
|---|---|---|---|---|
| Coils | 1 bit | read and write | relays, digital outputs | 00001 to 09999 |
| Discrete inputs | 1 bit | read only | switches, digital inputs | 10001 to 19999 |
| Input registers | 16 bit | read only | measured values | 30001 to 39999 |
| Holding registers | 16 bit | read and write | setpoints, configuration, often also measured values | 40001 to 49999 |

The five-digit numbers are the classic Modicon notation that many device manuals use. On the wire, every table starts at address 0. The address `40001` in a manual therefore means holding register 0, and `30010` means input register 9. Peakboard expects this zero-based protocol address, so we subtract the first display address of the table, for example 40001, before entering it. Values larger than 16 bits, such as 32-bit floats, span two consecutive registers, and the device manual says in which order the two halves come.

## Modbus function codes

The function code tells the server what to do. A handful of codes cover almost everything in practice:

| Code | Function |
|---|---|
| 01 | Read coils |
| 02 | Read discrete inputs |
| 03 | Read holding registers |
| 04 | Read input registers |
| 05 | Write single coil |
| 06 | Write single register |
| 15 | Write multiple coils |
| 16 | Write multiple registers |

## Modbus RTU, Modbus TCP and RS485

**Modbus RTU** is the original serial variant. It sends compact binary frames over RS485 (sometimes RS232) and checks them with a CRC. Most simple sensors and many meters only speak Modbus RTU, and all devices on one RS485 bus need the same baud rate and parity.

**Modbus TCP** carries the same requests in TCP/IP packets over a normal Ethernet network. The default port is 502. Instead of a CRC, it relies on TCP, and devices are found by their IP address.

Peakboard speaks Modbus TCP. To reach Modbus RTU devices, we put a small **Modbus RTU to Modbus TCP gateway** on the RS485 bus and connect it to the same network as the Peakboard Box. In Peakboard, we then enter the IP address of the gateway and the unit ID of the sensor. One gateway serves every device on its bus. Our article [Modbus RTU explained by reading a sensor from scratch](/modbus/modbus-rtu/) walks through exactly this setup with a temperature and humidity sensor.

## How Peakboard reads and writes Modbus

For reading, the **Modbus data source** in Peakboard Designer needs the IP address of the device, the unit ID, the data table (coils, discrete inputs, input registers or holding registers), the start address and the number of values. The preview in the data source dialog loads the values right away, which makes it a quick way to test a device. Formatting options such as a multiplier and a unit turn raw values like `235` into `23.5 °C` without any script.

For writing, we use Lua on the Modbus connection: `writesinglecoil` switches a coil, and `writesingleregister` sets a holding register. The [SLM-MX article](/I-O-Lets-Go-Synergy-Logic-SLM-MX.html) uses both to switch relays and set an analog output from buttons on the screen.

Many I/O modules offer Modbus TCP next to MQTT or OPC UA. Our [overview of I/O devices](/I-O-Lets-go-The-hitchikers-guide-to-I-O-devices.html) compares these options, and the [Advantech ADAM-6051](/I-O-Lets-Go-Advantech-ADAM-6051.html) article shows Modbus TCP as an alternative to MQTT on the same module.

## Modbus compared with OPC UA and MQTT

Modbus transports numbers in numbered registers and nothing else. Which register holds which value, in which unit and with which scaling, is written only in the device manual. [OPC UA](/category/opcua.html) describes data with names, types and structures and brings security built in, and [MQTT](/category/mqtt.html) distributes messages through a broker to any number of subscribers. For a single meter or sensor, Modbus is often the fastest way to the data; for larger plants, the three protocols frequently work side by side.

More on the Modbus connection in Peakboard is available on the [Peakboard page for Modbus](https://www.peakboard.com/en/data-connection/modbus).
