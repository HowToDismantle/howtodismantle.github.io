---
title: OPC UA
heading: What is OPC UA and how to use it with Peakboard
seo_title: What is OPC UA and how to use it with Peakboard
description: "What is OPC UA? The industrial interface, its information model, servers, security and the comparison with MQTT explained, and how Peakboard uses OPC UA."
category: opcua
layout: category
hub: true
weight: 1600
icon: fa-network-wired
permalink: /opc-ua/
redirect_from:
  - /category/opcua.html
faq:
  - q: What does OPC UA stand for?
    a: "OPC UA stands for Open Platform Communications Unified Architecture. OPC originally meant OLE for Process Control, after the Microsoft technology the first standard was built on. The OPC Foundation maintains OPC UA, and it is also published as the international standard IEC 62541."
  - q: What is the difference between OPC and OPC UA?
    a: "OPC, today called OPC Classic, is the older family of standards such as OPC DA from 1996. It is built on Microsoft COM and DCOM, so it only runs on Windows and is hard to use across networks and firewalls. OPC UA, first released in 2008, is platform independent, runs on PLCs, Linux and embedded devices, brings security with certificates and encryption, and describes data in an information model instead of a flat list of tags."
  - q: Is OPC UA TCP or UDP?
    a: "The classic client and server communication of OPC UA runs over TCP, usually with the binary protocol opc.tcp on port 4840, and alternatively over HTTPS. The PubSub extension, added in version 1.04, can also send messages over UDP multicast or through an MQTT broker."
  - q: How much does OPC UA cost?
    a: "Using OPC UA costs nothing in licence fees for the protocol itself. The specifications can be downloaded from the OPC Foundation, open source stacks such as open62541 exist, and tools such as UaExpert are free. Costs arise for commercial SDKs, gateways such as OPC UA servers for older PLCs, and certification of products."
---
OPC UA (Open Platform Communications Unified Architecture) is a platform-independent industrial interface standard in which a server publishes the data and functions of a machine as an address space of nodes with names, data types and units, and clients browse, read, subscribe to and call them over a secure connection. Most modern PLCs, I/O modules and MES systems offer an OPC UA server, and Peakboard connects to it with its OPC UA data source, without a gateway or extra software.

**Key takeaways**

- OPC UA describes data with meaning: every value is a node with a name, data type, unit and place in a hierarchy.
- An OPC UA server exposes this address space, and clients browse it, read and write values, subscribe to changes and call methods.
- Security is built in: certificates, signed and encrypted messages and user authentication.
- Peakboard reads and subscribes to OPC UA nodes, writes values, calls methods with building blocks and processes complex data types.

## How does OPC UA work?

OPC UA follows a client and server model. The **server** runs on the machine, in the PLC or in a gateway and offers its data. The **client**, for example a SCADA system, an MES or a Peakboard Box, connects to an endpoint such as `opc.tcp://192.168.1.10:4840`, chooses a security mode and opens a session.

Within the session, a client can do four things:

| Service | What happens | Typical use |
|---|---|---|
| Browse | walk through the hierarchy of nodes | find the right data points |
| Read and write | get or set the value of a node once | read a counter, set a setpoint |
| Subscribe | the server reports changes on its own | live dashboards and alarms |
| Call | run a method on an object | start an order, acknowledge an alarm |

Subscriptions are what makes OPC UA efficient: instead of asking for a value again and again, the client tells the server which nodes it monitors, and the server only sends changes.

## Information model and nodes

The heart of OPC UA is the **information model**. Everything on a server is a node: objects group related nodes (for example one machine), variables hold values, and methods are functions on an object. Every node has a **node ID**, such as `ns=3;s=AirConditioner_1.Temperature`, made of a namespace index and an identifier, and attributes such as its display name, data type and current value.

Because the nodes carry their own description, a client understands what `Temperature` means and in which unit it is measured, without a register list from a manual. Industry groups go one step further with **companion specifications**, standard models for machine types such as injection moulding machines or machine tools, so the same data appears under the same names on every manufacturer's machine.

Values can be simple numbers, strings and booleans or complex structures with arrays and nested objects. How Peakboard handles them is shown in [OPC UA complex data types](/opc-ua/opc-ua-complex-data-types/). How methods work is explained in [OPC UA methods](/opc-ua/opc-ua-methods/).

## What does an OPC UA server do?

An OPC UA server provides the address space, manages client sessions and checks who may read, write or call what. Many PLCs, such as the Siemens S7-1500 series, have a server built in that only needs to be switched on and filled with the released variables. Older controllers get an OPC UA server through a gateway or a software server on a PC that translates their native protocol. I/O modules such as the [ICP DAS U-7500 series](/I-O-Lets-Go-Unleashing-the-ICP-DAS-U-7500-series-for-cool-I-O-action-with-OPC-UA.html) and the [Pepperl+Fuchs IO-Link master](/I-O-Lets-Go-Going-crazy-for-Pepperl-Fuchs-IO-Link-Master-ICE2-8IOL-G65L-V1D.html) also bring their own server.

For first experiments, a [public OPC UA server](/OPC-UA-Basics-Getting-started-with-a-public-OPC-UA-server.html) is enough: it simulates air conditioners with temperature, setpoint and power consumption and needs no hardware at all.

## Security in OPC UA

Every client and every server identifies itself with an X.509 certificate, and both sides decide which certificates they trust. The security mode sets whether messages are only signed or signed and encrypted, and a security policy such as `Basic256Sha256` sets the algorithms. On top of that, users log on anonymously, with user name and password or with a user certificate. Germany's Federal Office for Information Security (BSI) has analysed the specification and found no systematic security flaws; in practice, the security of a plant depends on using these options instead of the convenient `None` mode.

## OPC UA compared with MQTT and Modbus

[MQTT](/mqtt/) only transports messages through a broker and leaves their meaning to the payload. It is lean and spreads data to many receivers at once, but a receiver has to know what a message contains. OPC UA carries the meaning with the data, offers methods and fine-grained security, and needs more resources on both sides. [Modbus](/modbus/) is the simplest of the three: numbered registers without names or units. The protocols meet in practice: OPC UA PubSub can send its messages through an MQTT broker, and gateways translate Modbus devices into OPC UA nodes.

## How Peakboard uses OPC UA

The **OPC UA data source** in Peakboard connects to a server endpoint, offers the available security modes and creates a client certificate if needed. In the node browser, we pick the nodes to subscribe to; the attributes show the current value, and **Enable listener** shows the incoming values live. Subscribed values update the controls automatically.

Building blocks write values back to nodes and, since Peakboard 4.2, call [OPC UA methods](/opc-ua/opc-ua-methods/) with or without return value. Arrays and nested structures arrive as JSON and are split into tables and single values with dataflows, as shown in [OPC UA complex data types](/opc-ua/opc-ua-complex-data-types/).

## Examples from this blog

- **Getting started:** a [public OPC UA server](/OPC-UA-Basics-Getting-started-with-a-public-OPC-UA-server.html) with simulated air conditioners, and a coffee machine controlled by [OPC UA methods](/opc-ua/opc-ua-methods/).
- **Data types:** dynamic arrays and the nested server status in [OPC UA complex data types](/opc-ua/opc-ua-complex-data-types/).
- **I/O modules:** the [ICP DAS U-7500 series](/I-O-Lets-Go-Unleashing-the-ICP-DAS-U-7500-series-for-cool-I-O-action-with-OPC-UA.html), the [Pepperl+Fuchs IO-Link master](/I-O-Lets-Go-Going-crazy-for-Pepperl-Fuchs-IO-Link-Master-ICE2-8IOL-G65L-V1D.html), the [Advantech ADAM-6051](/I-O-Lets-Go-Advantech-ADAM-6051.html) and the [overview of I/O devices](/I-O-Lets-go-The-hitchikers-guide-to-I-O-devices.html).

More about the OPC UA connection in Peakboard is on the [Peakboard OPC UA page](https://www.peakboard.com/en/data-connection/opc-ua).
