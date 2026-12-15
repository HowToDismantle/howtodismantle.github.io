---
layout: post
title: "Modbus TCP explained with a hands-on example in Peakboard"
description: "Modbus TCP explained: the MBAP header, port 502, the unit ID and the differences to Modbus RTU, with a hands-on example that reads an I/O module in Peakboard."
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
  - q: Is Modbus TCP or UDP?
    a: "Modbus TCP runs over TCP. The client opens a TCP connection to port 502 of the device and keeps it open for its requests, and TCP takes care of delivery and error checking. A Modbus variant over UDP exists, but it is rarely supported and plays no role in most plants."
  - q: Why use Modbus instead of Ethernet?
    a: "The two are not alternatives. Ethernet is the network that carries the data, and Modbus TCP is one of the protocols that run on top of it, next to others such as OPC UA, MQTT or EtherNet/IP. Modbus TCP is used because it is simple, open and supported by almost every PLC, I/O module, meter and gateway."
  - q: What port does Modbus TCP use?
    a: "Modbus TCP uses TCP port 502. The secure variant Modbus/TCP Security with TLS uses port 802. Some devices allow another port to be configured, and in networks with firewalls, port 502 has to be open between the client and the device."
permalink: /modbus/modbus-tcp/
---
Modbus TCP is the Ethernet variant of the Modbus protocol: a client sends the same requests as in Modbus RTU, wrapped in a small header and carried over a TCP connection to port 502 of the device, so PLCs, I/O modules and gateways can be read and written over a normal network, as Peakboard does with its Modbus data source.

**Key takeaways**

- Modbus TCP carries Modbus requests over TCP/IP, and devices listen on port 502 by default.
- The 7-byte MBAP header replaces the address and the CRC of Modbus RTU; error checking is left to TCP.
- The unit ID still exists in Modbus TCP: many devices ignore it, but gateways use it to reach the right device on an RS485 bus behind them.
- Peakboard reads Modbus TCP with its Modbus data source and writes coils and registers from Lua scripts.

## What is Modbus TCP?

Modbus was designed in 1979 for serial lines. Modbus TCP, published in 1999, takes the same request and response model to Ethernet. The client, for example a PLC, a SCADA system or a Peakboard Box, opens a TCP connection to the server, for example an I/O module, and sends requests such as "read 8 discrete inputs from address 0". The server answers on the same connection.

Everything a Modbus device offers stays the same: the four data tables coils, discrete inputs, input registers and holding registers, and the function codes that read and write them. Only the frame around the request changes.

## The Modbus TCP frame and the MBAP header

A Modbus TCP message starts with the 7-byte MBAP header (Modbus Application Protocol header), followed by the function code and the data:

| Part | Size | Content |
|---|---|---|
| Transaction ID | 2 bytes | Number chosen by the client, returned in the response to match requests and answers |
| Protocol ID | 2 bytes | Always `0` for Modbus |
| Length | 2 bytes | Number of bytes that follow |
| Unit ID | 1 byte | Device address, important behind gateways |
| Function code | 1 byte | What to do, for example `0x01` for reading coils |
| Data | up to 252 bytes | Start address and quantity, or the values |

Compared with Modbus RTU, there is no CRC at the end, because TCP already detects transmission errors, and there are no pauses between frames, because the length field says where a message ends.

## Modbus TCP port 502

Every Modbus TCP server listens on **TCP port 502** by default. This port is registered for Modbus at IANA, and almost every device uses it. A few points to keep in mind:

- **Firewalls:** port 502 has to be open from the client to the device. In segmented plant networks, this is the most common reason why a device answers a ping but not a Modbus request.
- **Other ports:** some devices and simulators allow another port, for example when several Modbus servers run on the same PC. The port is then entered in the client next to the IP address.
- **Port 802:** the secure variant Modbus/TCP Security wraps Modbus in TLS and uses port 802. Only a few devices support it so far.
- **No authentication on 502:** plain Modbus TCP has no login and no encryption. Anyone who reaches port 502 can read and write, so Modbus devices belong in a protected network segment.

## The unit ID in Modbus TCP

In Modbus RTU, the unit ID selects one device on the bus. In Modbus TCP, the IP address already selects the device, so many devices simply ignore the unit ID. The Synergy Logic SLM-MX bus coupler, for example, answers to any unit ID.

The unit ID becomes important behind a gateway. A gateway from Modbus TCP to Modbus RTU has one IP address, but several sensors on its RS485 bus. It forwards each request to the device whose unit ID is in the MBAP header. Our [Modbus RTU article](/modbus/modbus-rtu/) uses exactly this setup.

## Modbus TCP and Modbus RTU compared

| | Modbus TCP | Modbus RTU |
|---|---|---|
| Physical layer | Ethernet | Serial, usually RS485 |
| Addressing | IP address, plus unit ID behind gateways | Unit ID 1 to 247 |
| Error check | TCP/IP | CRC-16 in every frame |
| Speed | 10/100 Mbit/s and more | Typically 9600 to 115200 baud |
| Several clients | Yes, each with its own TCP connection | No, one client per bus |
| Cabling | Standard network cables and switches | Two-wire bus with termination |
| Typical devices | PLCs, I/O modules, gateways, energy meters | Sensors, meters, drives |

## Is Modbus TCP real-time capable?

Not in the strict sense. Modbus TCP runs on standard Ethernet and TCP/IP, which give no guaranteed response times, and the client polls the device in its own cycle. On a local network, a single request usually takes a few milliseconds, which is fast enough for dashboards, monitoring and most control tasks. For motion control or safety functions with guaranteed cycle times, real-time protocols such as Profinet IRT or EtherCAT are used instead.

## Hands-on: reading an I/O module with Modbus TCP in Peakboard

Peakboard speaks Modbus TCP natively. The Modbus data source needs three connection fields and three details:

1. **Server (Slave):** the IP address of the device.
2. **Port:** `502`, unless the device uses another port.
3. **Unit ID:** `1`, or the bus address of the device behind a gateway.
4. **Function code:** which data table to read, for example `Read coils (0x01)` or `Read discrete inputs (0x02)`.
5. **Start address:** the zero-based address of the first value.
6. **Number of datapoints:** how many values to read.

The following data source reads the state of a digital output of an Advantech ADAM-6051 I/O module, which the module's Modbus table lists at coil 17, so the zero-based start address is 16:

![Peakboard Modbus data source reading coil 16 of an Advantech ADAM-6051 I/O module over Modbus TCP on port 502 with unit ID 1](/assets/2026-05-11/peakboard-modbus-tcp-data-source-adam-6051.png)

The second example reads eight digital inputs of a Synergy Logic SLM-MX bus coupler with function code 2 and a reload interval of one second, fast enough for live I/O:

![Peakboard Modbus data source reading eight discrete inputs of a Synergy Logic SLM-MX coupler every second via Modbus TCP](/assets/2026-10-05/peakboard-modbus-data-source-discrete-inputs-slm-sim-8.png)

The preview returns one column, named after the start address, such as `Data_From_16`, with one row per datapoint. Writing works from a script on the shared connection, for example `writesinglecoil(0, true)` to switch the first relay on. The full example with reading and writing is in our article on the [Synergy Logic SLM-MX](/hardware/io-modules/synergy-logic-slm-mx/).

## More Modbus articles

All steps from the device manual to a correct value, including address conversion and scaling, are collected in [How to read Modbus registers step by step with Peakboard](/modbus/read-modbus-registers/). The serial side, with RS485 wiring and a gateway, is shown in [Modbus RTU explained](/modbus/modbus-rtu/). Registers, function codes and the history of the protocol are on our [Modbus](/modbus/) page, and the Modbus data source itself is described on the [Peakboard Modbus page](https://www.peakboard.com/en/data-connection/modbus).
