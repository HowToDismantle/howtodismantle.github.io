---
layout: post
title: "I/O, Let's go - The hitchhiker's guide to I/O devices"
description: "I/O devices connect buttons, light barriers and traffic lights to Peakboard. We compare the five most common connection types and introduce five I/O modules."
date: 2024-09-15 12:00:00 +0200
tags: hardware mqtt api opcua modbus
image: /assets/2024-09-15/title.png
read_more_links:
  - name: Unleashing the ICP DAS ET-2254 with MQTT and Peakboard
    url: /hardware/io-modules/icp-das-et-2254/
redirect_from:
  - /I-O-Lets-go-The-hitchikers-guide-to-I-O-devices.html
permalink: /hardware/io-modules/io-devices-guide/
---
I/O devices connect simple sensors such as buttons, light barriers and temperature sensors, and actuators such as traffic lights and sirens, to a network, and Peakboard talks to them over OPC UA, MQTT, REST, Modbus or a direct connection. In this article, we compare these five connection types and introduce five [I/O modules](/hardware/io-modules/) with their strengths.

In this blog, we've explained how to connect various devices to Peakboard, and build beautiful applications. One family of devices is I/O devices. These are used to connect any kind of sensor, like light barriers, buttons, and temperature sensors. On the output side, we often see actors like traffic lights and sound alarms.

On the market, there are literally hundreds of these I/O devices, and the vast majority of them work very well with Peakboard. This can be confusing for customers who have just started their journey and are trying to figure out which brand or device they want to build their architecture on.

In this article, we'll take a look at the five most common ways for connecting a Peakboard Box to an I/O device. We'll also introduce five I/O devices and their features.

## Technical connectivity

There are countless ways to connect to I/O devices, but these five are the most common among Peakboard customers.

1. **OPC UA.** The I/O device exposes an OPC UA endpoint and Peakboard connects as a client to this OPC UA server. Depending on the device, the number of Peakboard clients might be limited to 3 or 5.
2. **MQTT.** The I/O device is connected to an MQTT broker, and Peakboard also connects to this broker. The bidirectional dataflow is established by exchanging messages through MQTT topics.
3. **Modbus.** The I/O device exposes a Modbus TCP endpoint and can be addressed by using the Modbus data source in the Peakboard application.
4. **REST API.** The I/O device exposes a REST API endpoint that Peakboard can use with the JSON data source.
5. **PLC.** The I/O device is not directly connected to the network, but instead connected to a PLC. In this case, the Peakboard application talks to the PLC (could be Siemens, Mitsubishi, Rockwell, or any other). This method only makes sense when the Peakboard app already uses this PLC connection for other activities.

### Advantech WISE-4012

The Advantech WISE-4012 comes with the following:

* 4 Analog / Digital Inputs
* 2 digital outputs

It supports MQTT, REST API, and Modbus access. It's meant to only be used with Wi-Fi, so no LAN plug is available.

Estimated cost: 160 EUR

Here's a relevant article on this blog: [Understanding the Advantech WISE-4012 module and use Peakboard to do some magic with it
](/hardware/io-modules/advantech-wise-4012/)

[Click here to jump directly to the vendor](https://buy.advantech.eu/SRP-IoT-Gateways/IoT-Gateways-Devices-IoT-Wireless-I-O/model-WISE-4012-AE.htm?gad_source=1&gclid=Cj0KCQjw6uWyBhD1ARIsAIMcADqrDuho0MeX74GCqbDntv0ghvNkM322MBmhCc3lf9Dh2iv-wFQGe7AaAl6ZEALw_wcB)

![Advantech WISE-4012 wireless I/O module with antenna and green terminal block, an I/O device option for Peakboard](/assets/2024-09-15/010.png)

### ICP DAS ET-2254

The ET-2254 is perfect for wired networks. It offers 16 I/O ports that can be freely defined as either input or output. Access is possible through MQTT and Modbus.

Estimated cost: 173 EUR

Here's a relevant article on this blog: [Unleashing the ICP DAS ET-2254 with MQTT and Peakboard](/hardware/io-modules/icp-das-et-2254/)

[Click here to jump directly to the vendor](https://www.icpdas.com/en/product/ET-2254)

![ICP DAS ET-2254 DIN rail I/O module with 16 DIO channels and orange terminal block, a wired I/O option for Peakboard](/assets/2024-09-15/020.png)

### ICP DAS U-7560M

The U-7500 series comes with an OPC UA interface for super easy connectivity. It has 6 inputs and 6 outputs. It also supports MQTT, but OPC UA is preferable to MQTT if both are available.

Estimated cost: 176 EUR

Here's a relevant article on this blog: [I/O, Let's Go - Unleashing the ICP DAS U-7500 series for cool I/O action with OPC UA ](/hardware/io-modules/icp-das-u-7500/)

[Click here to jump directly to the vendor](https://icpdas-europe.com/Remote-I-O-Module/MQTT/U-7560M-CR)

![ICP DAS UA-7560M Ethernet I/O module with six relay outputs, six digital inputs and PoE port, connected to Peakboard](/assets/2024-09-15/030.png)

### Pepperl+Fuchs IO-Link-Master ICE2-8IOL-G65L-V1D

This device supports IO-Link devices and sensors. The configuration via the web interface is easy.

For the connectivity, you can choose between OPC, MQTT and Modbus. The nice thing with OPC UA is that the attributes of the connected IO-Link device are reflected in the node structure. This makes it easy to connect and find the right values during design time. The downside is that IO-link-related devices are usually much more expensive.

Estimated cost: 700-900 EUR

Here's a relevant article on this blog: [I/O, Let's Go - Going crazy for Pepperl+Fuchs IO-Link-Master ICE2-8IOL-G65L-V1D](/hardware/io-modules/pepperl-fuchs-io-link-master/)

[Click here to jump directly to the vendor](https://www.pepperl-fuchs.com/germany/de/classid_4996.htm?view=productdetails&prodid=96749
)

![Pepperl+Fuchs IO-Link Master ICE2-8IOL-G65L-V1D with eight M12 ports, OPC UA and Modbus TCP labels, for Peakboard](/assets/2024-09-15/040.jpg)

### Advantech ADAM-6051

The Advantech ADAM-6051 is a compact, Ethernet-based I/O module with the following:

* 12 digital inputs
* 2 digital outputs
* 2 built-in counters

It supports MQTT, Modbus/TCP, and SNMP protocols. Configuration is done via a desktop tool or web interface. The MQTT integration is straightforward and works well with Peakboard.

Estimated cost: 150 EUR

Here's a relevant article on this blog: [I/O, Let's Go - Advantech ADAM-6051](/hardware/io-modules/adam-6051/)

[Click here to jump directly to the vendor](https://www.advantech.com/en-us/products/a67f7853-013a-4b50-9b20-01798c56b090/adam-6051/mod_553e7ce9-ca10-4990-a130-0033d1b28566)

![Advantech ADAM-6051 blue Ethernet data acquisition module with 12 digital inputs, 2 outputs and counters, for Peakboard](/assets/2024-09-15/050.png)

### Synergy Logic SLM-MX

The SLM-MX is the odd one out on this list, because on its own it has no I/O at all. It's a bus coupler: modules click onto the same DIN rail beside it, and it maps up to 8 of them into one Modbus register table behind a single IP address.

* 8 module slots behind one IP address and one Peakboard connection
* Modules available for discrete in and out, relays, 0-20 mA, 0-10 V and thermocouples
* An input simulator module with real toggle switches, which makes testing possible with nothing wired

Modbus TCP is the only option - there's no MQTT, no OPC UA and no web interface, and configuration happens through a Windows desktop tool. The trade is flexibility for convenience: we pick modules instead of picking a different product when the I/O count grows, but the address map depends on which modules are fitted rather than on what's printed in a datasheet.

Estimated cost: 99 USD for the coupler, around 191 USD for a usable 16-input node

Here's a relevant article on this blog: [I/O, Let's Go - Synergy Logic SLM-MX](/hardware/io-modules/synergy-logic-slm-mx/)

[Click here to jump directly to the vendor](https://www.synergy-logic.com/)

![Synergy Logic SLM-MX bus coupler with SIM-8 input simulator, RLY-16 relay and AI4-AO2-mA modules on a rail for Peakboard](/assets/2024-09-15/060.jpg)

## Overview


|  | WISE-4012​ | ET-2254​​ | U-7560M CR​​ | IO-Link​​ | ADAM-6051 | SLM-MX |
| ------------- | ------------- |
| WLAN​  | X |  |  |  |  |  |
| Ethernet​  |  | X | X | X | X | X |
| OPC-UA​  |  |  | X | X |  |  |
| MQTT​  | X | X | X | X | X |  |
| Modbus​  | X | X |  | X | X | X |
| IO-Link  |  |  |  | X |  |  |


