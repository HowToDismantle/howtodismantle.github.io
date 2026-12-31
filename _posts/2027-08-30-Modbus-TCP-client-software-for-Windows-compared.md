---
layout: post
title: "Modbus TCP client software for Windows compared"
description: "Modbus TCP clients for Windows compared: free and commercial tools such as Modbus Poll, QModMaster and mbpoll, and how Peakboard previews register values."
date: 2023-03-01 00:00:00 +0000
tags: modbus
read_more_links:
  - name: Modbus TCP explained
    url: /modbus/modbus-tcp/
  - name: Read Modbus registers step by step
    url: /modbus/read-modbus-registers/
  - name: Other Modbus topics
    url: /modbus/
faq:
  - q: Is there a free software for Modbus communication?
    a: "Yes. QModMaster and mbpoll are free open source clients that read and write coils and registers over Modbus TCP and Modbus RTU, and the Radzio Modbus Master Simulator is a free graphical client for Windows. Commercial tools such as Modbus Poll offer a time-limited trial for first tests."
  - q: What is a Modbus TCP client?
    a: "A Modbus TCP client is the program that sends requests to a Modbus device over Ethernet, usually to port 502, and receives the answers. The device, such as a PLC, an energy meter or an I/O module, is the server and only answers. Test tools, SCADA systems and dashboards such as Peakboard are all Modbus TCP clients."
  - q: Which software reads Modbus TCP data?
    a: "For tests, tools such as Modbus Poll, QModMaster or mbpoll read coils and registers and show the raw values. For permanent use, SCADA systems, PLCs, edge gateways and dashboard software such as Peakboard read the same data and display or process it. All of them need the IP address, the port, the unit ID, the function code and the start address."
permalink: /modbus/modbus-tcp-client/
---
A Modbus TCP client is a program that sends requests to a Modbus device over Ethernet and shows the values of its coils and registers, and for Windows there are free test clients such as QModMaster, mbpoll and the Radzio Modbus Master Simulator, the commercial standard tool Modbus Poll, and the Peakboard Designer, whose Modbus data source shows a preview of the values.

**Key takeaways**

- A test client is the quickest way to check whether a Modbus device answers and whether the register addresses from the manual are right.
- Modbus Poll is the most widely used commercial tool, and QModMaster, mbpoll and the Radzio Modbus Master Simulator are free alternatives.
- Every client needs the same five values: IP address, port 502, unit ID, function code and start address.
- The Peakboard Designer loads a preview of the values directly in the Modbus data source, but a data source with a connection has to be created first.

## What is a Modbus TCP client?

Modbus follows a client and server model, which older documents call master and slave. The **server** is the device: a PLC, an energy meter, an I/O module or a gateway in front of RS485 devices. It holds the data in its coils and registers and only answers. The **client** asks: it sends a request with a function code and an address to port 502 and receives the values. How such a request looks on the wire is explained in [Modbus TCP explained with a hands-on example](/modbus/modbus-tcp/).

Test clients exist to look into a device before building an application: does the device answer at all, is the unit ID right, which table and which address hold the value, and do the values have to be scaled. Once that is clear, the production client, for example a SCADA system or a Peakboard dashboard, reads the same addresses.

## Modbus TCP clients for Windows compared

| Client | License | Protocols | Highlights |
|---|---|---|---|
| Modbus Poll (Witte Software) | Commercial, time-limited trial | Modbus TCP, RTU, ASCII | The standard tool for many integrators, with several read windows at once, data formats from 16-bit integer to 64-bit float, logging and a traffic monitor |
| QModMaster | Open source | Modbus TCP, RTU | Graphical client for Windows and Linux, reads and writes all four tables and shows the raw bus traffic |
| Radzio Modbus Master Simulator | Free | Modbus TCP, RTU | Small graphical client for Windows that reads and writes coils and registers |
| mbpoll | Open source | Modbus TCP, RTU | Client for the command line, useful in scripts and on gateways without a desktop |
| Simply Modbus TCP Client | Commercial, free demo | Modbus TCP | Shows each request and answer byte by byte, good for learning the frame structure |
| Peakboard Designer | Part of Peakboard | Modbus TCP | Preview of the values inside the Modbus data source, directly connected to the dashboard |

For a first look at an unknown device, Modbus Poll or QModMaster are the usual choice. On a machine without a desktop, such as a Linux gateway, mbpoll does the job in a terminal. A request with mbpoll that reads two holding registers from address 0 of unit 1 looks like this:

```
mbpoll -m tcp -a 1 -t 4 -r 1 -c 2 192.168.1.50
```

Note that mbpoll counts the reference from 1 by default, so `-r 1` is the protocol address 0. The same off-by-one question comes up in almost every tool; [Modbus register types and addresses explained](/modbus/modbus-register/) shows how to convert the addresses.

## What every Modbus client needs

The settings are the same in every tool:

1. **IP address and port:** the address of the device or gateway, and port 502 unless the device uses another one.
2. **Unit ID:** the device address. Directly connected devices often accept any value or 1, while a gateway passes requests with the unit ID to the right RS485 device.
3. **Function code:** decides the table, for example 03 for holding registers or 04 for input registers. The [reference table of Modbus function codes](/modbus/modbus-function-codes/) lists all codes.
4. **Start address and quantity:** where to start reading and how many coils or registers.
5. **Data format:** how to interpret the values, such as unsigned, signed, or 32-bit float across two registers.

If a device does not answer at all, the IP address, the port or a firewall is the problem. If it answers with an exception, the connection works and the function code or address is wrong.

## The Peakboard Designer as a Modbus client

Peakboard is a Modbus TCP client as well, and the Modbus data source in the Designer offers what a test client needs. In the data source dialog, we enter the IP address, port, unit ID, function code, start address and number of datapoints. **Load data** then shows the current values in the preview, one row per coil or register, without placing a single control on the screen.

![Peakboard Modbus data source reading 16 coils of a Synergy Logic SLM-RLY-16 relay module with the values shown in the preview](/assets/2026-10-05/peakboard-modbus-data-source-coils-slm-rly-16.png)

The preview makes it easy to try different function codes and addresses until the right values appear, and the **Signed** option shows right away whether a value is a signed integer.

![Peakboard Modbus data source with function code 0x04 and start address 1 for reading temperature and humidity registers](/assets/2024-04-24/030.png)

The limitation is that the preview lives inside a data source: before the first value is visible, a data source with a connection has to exist, and the Designer works with Modbus TCP only, so RS485 devices need a gateway. For a quick scan of a completely unknown device, a standalone client such as Modbus Poll or QModMaster is faster. Once the addresses are known, the Designer has the advantage that the values are already in the application. All steps from the manual to a correctly scaled value are in [How to read Modbus registers step by step with Peakboard](/modbus/read-modbus-registers/).

## More Modbus articles

The protocol behind these tools is explained in [Modbus TCP explained with a hands-on example in Peakboard](/modbus/modbus-tcp/). All Modbus articles are collected on our [Modbus](/modbus/) page, and the Modbus data source itself is described on the [Peakboard Modbus page](https://www.peakboard.com/en/data-connection/modbus).
