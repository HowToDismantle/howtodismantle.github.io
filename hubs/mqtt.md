---
title: MQTT
heading: What is MQTT and how to use it with Peakboard
seo_title: What is MQTT and how to use it with Peakboard
description: "What is MQTT? The publish and subscribe protocol, brokers, topics and QoS explained for the shop floor, and how Peakboard receives and sends MQTT messages."
category: mqtt
layout: category
hub: true
weight: 1300
icon: fa-broadcast-tower
permalink: /mqtt/
redirect_from:
  - /category/mqtt.html
faq:
  - q: What does MQTT stand for?
    a: "MQTT originally stood for MQ Telemetry Transport, named after IBM's MQ Series products. Today MQTT is no longer treated as an acronym but as the name of the protocol, which OASIS maintains as an open standard and which is also published as ISO/IEC 20922."
  - q: Is MQTT still relevant?
    a: "Yes. MQTT is the most widely used messaging protocol for IoT and is growing in manufacturing, where sensors, I/O modules, gateways, scanners and edge devices publish their data to a broker. Concepts such as the Unified Namespace and the Sparkplug B specification build directly on MQTT."
  - q: What are the downsides of using MQTT?
    a: "MQTT needs a broker, which every client depends on, so the broker has to be reliable. The protocol does not define what a payload means, so every device can send its own JSON or binary format. Security is not on by default: TLS, user names and access rules have to be configured on the broker. MQTT 3.1.1 also has no built-in request and response pattern."
  - q: Is MQTT better than HTTP?
    a: "For many small, frequent messages from many devices, yes. An MQTT client keeps one TCP connection open, the fixed header is only two bytes, and the broker pushes new values to every subscriber at once, while HTTP opens a request for every exchange and the receiver has to poll for changes. For one-off requests, file transfers or classic web APIs, HTTP is the better choice."
---
MQTT is a lightweight publish and subscribe protocol in which devices send messages to a central broker under a topic, and the broker forwards each message to every client that subscribed to that topic, so senders and receivers never connect to each other directly. In manufacturing, sensors, I/O modules, scanners and gateways publish their values via MQTT, and Peakboard subscribes to these topics with its MQTT data source and publishes messages back to the broker.

**Key takeaways**

- MQTT decouples senders and receivers: every client only talks to the broker.
- Topics such as `plant1/line2/press/temperature` sort the messages into a hierarchy, and wildcards subscribe to many topics at once.
- MQTT runs over TCP on port 1883, or 8883 with TLS, and offers three quality of service levels.
- Peakboard reads MQTT topics as a data source, sends messages from building blocks or scripts, and a Peakboard Box can even run the broker itself.

## How does MQTT work?

MQTT knows two roles: clients and the broker. A client that sends data **publishes** a message under a topic. A client that wants data **subscribes** to one or more topics. The [MQTT broker](/mqtt/mqtt-broker/) sits in the middle, receives every message and hands it to all subscribers of the topic. A temperature sensor therefore does not need to know whether one dashboard, three dashboards or a database are interested in its values; it publishes once, and the broker does the rest.

Every client opens a TCP connection to the broker and keeps it open. A small keep alive packet tells the broker that the client is still there. If a client drops out unexpectedly, the broker can publish its **last will**, a message the client registered when it connected, for example `offline` under `plant1/line2/press/status`. A **retained** message is stored by the broker and delivered to every new subscriber immediately, so a dashboard that starts later still sees the last known value.

MQTT was developed in 1999 by Andy Stanford-Clark (IBM) and Arlen Nipper to monitor oil pipelines over expensive satellite links, which explains why it is so economical with bandwidth. The two versions in use today are MQTT 3.1.1 and MQTT 5.0, both open OASIS standards.

## Topics and wildcards

A topic is a text string with levels separated by slashes, such as `plant1/line2/press/temperature`. Topics do not have to be created in advance; the broker accepts any topic a client publishes to. They are case sensitive, so `Line2` and `line2` are two different topics.

Subscribers can use two wildcards:

| Wildcard | Meaning | Example | Matches |
|---|---|---|---|
| `+` | exactly one level | `plant1/+/press/temperature` | the press temperature of every line in plant 1 |
| `#` | all remaining levels | `plant1/line2/#` | every message from line 2 |

A clear topic structure, for example site, area, line, machine and value, keeps a growing number of devices manageable. Our [Shelly temperature dashboard](/mqtt/shelly-mqtt/) shows how a real device structures its topics.

## Quality of service levels

MQTT lets every publisher and subscriber choose how reliably a message is delivered:

| QoS | Name | Delivery | Typical use |
|---|---|---|---|
| 0 | at most once | sent once, no confirmation | frequent sensor values where a lost value does not matter |
| 1 | at least once | repeated until confirmed, duplicates possible | events and alarms |
| 2 | exactly once | four-step handshake, no duplicates | counters and bookings that must not be doubled |

Higher levels cost more packets and time. For most dashboard values QoS 0 or 1 is enough.

## What is needed for MQTT?

An MQTT setup needs three things: a broker, clients and a network connection between them. Brokers such as Eclipse Mosquitto, HiveMQ or EMQX are available as free open source editions, and public test brokers such as `test.mosquitto.org` are useful for first experiments. MQTT itself is an open, royalty-free standard, so using it costs nothing; costs only arise for commercial broker editions or cloud services. For production data, a private broker with TLS and user accounts is the right choice.

## How Peakboard uses MQTT

The **MQTT data source** in Peakboard connects to a broker with its address, port and, if needed, user name, password and TLS. It subscribes to one or more topics, and a data path picks the needed value out of a JSON message, so no script is necessary to unpack it. With **Enable listener** the dialog of the data source opens the MQTT Tester, which shows incoming messages per topic live before a single control is placed.

Sending works the other way round: a building block or a script publishes a message to a topic on the same connection. Our [ProGlove scanner feedback](/Barcode-Bliss-Part-II-Sending-Feedback-to-ProGlove-Scanners.html) article sends a JSON string to a scanner this way.

For small setups, a Peakboard Box can also be the broker itself, using the MQTT Server extension described in [MQTT broker explained](/mqtt/mqtt-broker/). Incoming messages can be stored for later analysis, as shown in [Hub Flows I](/Hub-FLows-I-Getting-started-and-learn-how-to-historize-MQTT-messages.html).

## Examples from this blog

- **Buttons and alarms:** an [MQTT button with the Shelly Button1](/mqtt/mqtt-button/) switches between three alarm states, and the [smart.click button](/Dismantle-the-smart.click-button-How-to-build-an-order-and-alert-system-with-a-narrowband-IoT-button.html) builds an order and alert system.
- **Sensors:** the [Shelly H&T Gen3](/mqtt/shelly-mqtt/) sends temperature and humidity, and [LoRaWAN sensors](/From-Sensor-to-Screen-Hooking-up-LoRaWAN-to-Peakboard-via-The-Things-Network.html) arrive via The Things Network.
- **I/O modules:** the [ICP DAS ET-2254](/I-O-Lets-Go-Unleashing-the-ICP-DAS-ET-2254-with-MQTT-and-Peakboard.html) and the [Advantech WISE-4012](/I-O-Lets-go-Understanding-the-Advantech-WISE-4012-module-and-use-Peakboard-to-do-some-magic-with-it.html) publish their inputs via MQTT.
- **Workflows:** [n8n](/mqtt/n8n-mqtt/) and [Node-RED](/Integrating-Node-RED-and-Peakboard-Part-II-Sending-Alerts-to-an-Peakboard-application.html) pass data to Peakboard through a broker.

## MQTT compared with Modbus and OPC UA

[Modbus](/modbus/) is a simple request and response protocol: the client asks a device for numbered registers, and the values carry no names or units. [OPC UA](/category/opcua.html) offers a browsable information model with data types, methods and security, but needs more resources on both sides. MQTT only moves messages and leaves their meaning to the payload, which makes it the lightest of the three and the easiest way to bring many devices together. In practice, the protocols are combined: a gateway reads Modbus or OPC UA and publishes the values to an MQTT broker.

More about the MQTT connection in Peakboard is on the [Peakboard MQTT page](https://www.peakboard.com/en/data-connection/mqtt).
