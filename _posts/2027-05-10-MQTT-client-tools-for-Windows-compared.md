---
layout: post
title: "MQTT client tools for Windows compared"
description: "MQTT clients for Windows compared: free tools such as MQTT Explorer, MQTTX and mosquitto_sub, and how the MQTT Tester in Peakboard shows live messages."
date: 2023-03-01 00:00:00 +0000
tags: mqtt
image: /assets/2027-05-10/title.jpg
image_header: /assets/2027-05-10/title.jpg
bg_alternative: true
read_more_links:
  - name: MQTT broker explained
    url: /mqtt/mqtt-broker/
  - name: MQTT topics and wildcards explained
    url: /mqtt/mqtt-topics/
  - name: Other MQTT topics
    url: /mqtt/
faq:
  - q: Which software shows MQTT data?
    a: "Any MQTT client that subscribes to a topic shows the messages published on it. For tests, graphical tools such as MQTT Explorer and MQTTX show the topics as a tree or as a chat, and mosquitto_sub prints them in the console. For permanent use, dashboards such as Peakboard, SCADA systems or Node-RED subscribe to the same topics and display or process the data."
  - q: Is there a free MQTT client for Windows?
    a: "Yes. MQTT Explorer and MQTTX are free open source clients with a graphical interface for Windows, macOS and Linux. The command-line tools mosquitto_pub and mosquitto_sub come with the free Mosquitto installer, and MQTT.fx is available as a free older version or as the commercial MQTT.fx 5."
  - q: What is an MQTT client?
    a: "An MQTT client is any program or device that connects to an MQTT broker to publish messages on topics, subscribe to topics, or both. Sensors, PLCs and gateways are clients that publish, while dashboards and test tools are clients that subscribe. Clients never talk to each other directly; every message goes through the broker."
permalink: /mqtt/mqtt-client/
---
An MQTT client is any program that connects to an MQTT broker to publish or subscribe to messages, and for Windows there are free test clients such as MQTT Explorer, MQTTX and the command-line tools mosquitto_pub and mosquitto_sub, while the Peakboard Designer shows incoming messages per topic live in its MQTT Tester.

**Key takeaways**

- A test client is the quickest way to check whether a broker is reachable and which topics and payloads arrive.
- MQTT Explorer shows all topics as a tree, MQTTX works like a chat app with one window per connection, and mosquitto_sub prints messages in the console.
- Every client needs the same information: broker address, port, client ID, login and the topic filter to subscribe to.
- The Peakboard Designer shows incoming messages in the MQTT Tester of the data source, but a data source with a working connection has to be created first.

## What is an MQTT client?

MQTT follows a publish and subscribe model with a broker in the middle. A **client** connects to the [MQTT broker](/mqtt/mqtt-broker/) and does one or both of two things: it **publishes** messages on a topic, such as a sensor sending its temperature to `hall1/line2/temperature`, or it **subscribes** to a topic filter and receives every message that matches. Clients never talk to each other directly.

So a temperature sensor, a PLC with an MQTT module and a dashboard are all MQTT clients. Test clients exist to look into a broker before building an application: does the connection work, which topics exist, what do the payloads look like, and how often do they arrive. Once that is clear, the production client, for example a Peakboard dashboard, subscribes to the same topics.

## MQTT clients for Windows compared

| Client | License | Interface | Highlights |
|---|---|---|---|
| MQTT Explorer | Free, open source | Graphical, Windows, macOS, Linux | Shows all topics of a broker as a tree, with history, diff of JSON payloads and simple charts for numeric values |
| MQTTX (EMQ) | Free, open source | Graphical, Windows, macOS, Linux; also as CLI and web version | Works like a chat app: one window per connection, messages as bubbles, several connections side by side |
| mosquitto_pub and mosquitto_sub | Free, open source | Command line | Come with the Mosquitto broker; ideal for scripts, quick tests and machines without a desktop |
| MQTT.fx (Softblade) | Older version free, MQTT.fx 5 commercial | Graphical, Windows, macOS, Linux | Long-established client with scripting and broker status views |
| Peakboard Designer | Part of Peakboard | Graphical, Windows | MQTT Tester inside the MQTT data source, directly connected to the dashboard |

For a first look at an unknown broker, MQTT Explorer is the usual choice, because the topic tree shows at a glance what is going on. MQTTX is the better fit for testing a conversation between several clients. On a gateway or server without a desktop, mosquitto_sub does the job:

```
mosquitto_sub -h 192.168.1.50 -p 1883 -t "hall1/#" -v
```

The `#` wildcard subscribes to everything below `hall1`, and `-v` prints the topic in front of each message. How topic filters and wildcards work is explained in [MQTT topics and wildcards explained](/mqtt/mqtt-topics/).

## What every MQTT client needs

The settings are the same in every tool:

1. **Broker address and port:** host name or IP address of the broker, port 1883 for plain MQTT or 8883 for MQTT over TLS.
2. **Client ID:** a unique name per connection. Two clients with the same ID throw each other off the broker, so most tools generate a random ID.
3. **Login:** anonymous, user name and password, or a client certificate, depending on what the broker allows.
4. **Topic filter:** what to subscribe to, such as `hall1/+/temperature` or `#` for everything. Subscribing to `#` on a busy broker produces a lot of traffic, so a narrower filter is better outside of first tests.
5. **QoS:** the delivery guarantee for the subscription. For a test client, QoS 0 is usually enough; [MQTT QoS levels 0, 1 and 2 explained](/mqtt/mqtt-qos/) covers the differences.

If a client cannot connect at all, the address, the port, a firewall or the login is the problem. If it connects but nothing arrives, the topic filter does not match the topics the devices publish on.

## The Peakboard Designer as an MQTT client

Peakboard is an MQTT client as well, and the MQTT data source in the Designer offers what a test client needs. In the data source dialog, we enter the broker, port, login and one or more subscriptions with topic filter and QoS. **Enable listener** then opens the **MQTT Tester** next to the settings, which shows the incoming messages per topic live, without placing a control on the screen and without running the application.

![Peakboard MQTT data source with broker, port 1883, a subscription with a wildcard topic filter and the MQTT Tester pane](/assets/2025-02-21/060.png)

The limitation is that the MQTT Tester lives inside a data source: before the first message is visible, a data source with a working connection and a subscription has to exist. For a quick look at everything on a completely unknown broker, a standalone client such as MQTT Explorer is faster. Once the topics are known, the Designer has the advantage that the subscriptions are already in the application.

## More MQTT articles

How a broker works and how to run one directly on a Peakboard Box is explained in [MQTT broker explained and how to run one on a Peakboard Box](/mqtt/mqtt-broker/). All MQTT articles are collected on our [MQTT](/mqtt/) page, and the MQTT data source itself is described on the [Peakboard MQTT page](https://www.peakboard.com/en/data-connection/mqtt).
