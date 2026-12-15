---
layout: post
title: "MQTT broker explained and how to run one on a Peakboard Box"
description: "What an MQTT broker is, why MQTT needs one, and how the MQTT Server extension turns a Peakboard Box into a broker for small setups without an extra server."
date: 2025-02-21 00:00:00 +0000
tags: mqtt
image: /assets/2025-02-21/title.png
image_header: /assets/2025-02-21/title_landscape.png
read_more_links:
  - name: MQTT Server Extension
    url: https://templates.peakboard.com/extensions/MQTT-Server/index
  - name: Other MQTT topics
    url: /mqtt/
downloads:
  - name: MQTTDIY.pbmx
    url: /assets/2025-02-21/MQTTDIY.pbmx
redirect_from:
  - /DIY-Guide-Transform-Your-Peakboard-Box-into-an-MQTT-Server.html
faq:
  - q: Can MQTT work without a broker?
    a: "No. MQTT is built on publish and subscribe, and every message goes through a broker that forwards it to the subscribers of its topic. Clients never connect to each other directly, so even a setup with one sensor and one application needs a broker, which can also run on a Peakboard Box with the MQTT Server extension."
  - q: Is there a free MQTT broker?
    a: "Yes. Open source brokers such as Eclipse Mosquitto, the EMQX open source edition and the HiveMQ community edition cost nothing and can run on own hardware. Public test brokers such as test.mosquitto.org are free as well, but they are open to everyone and only suitable for tests."
  - q: What is the most used MQTT broker?
    a: "Eclipse Mosquitto is one of the most widely used MQTT brokers, because it is open source, lightweight and runs on anything from a Raspberry Pi to a server. For large clustered installations, EMQX and HiveMQ are common choices."
permalink: /mqtt/mqtt-broker/
---
An MQTT broker is the central server that receives every message from publishing clients and forwards it to all clients that subscribed to its topic, so senders and receivers never need to know each other. With the MQTT Server extension, a Peakboard Box runs such a broker itself, which saves a separate server in small setups with a few sensors. Our [MQTT overview](/mqtt/) explains the protocol around it.

**Key takeaways**

- An MQTT broker, also called an MQTT server, receives every published message and forwards it to all clients that subscribed to its topic.
- MQTT always needs a broker, because clients never talk to each other directly.
- Open source brokers such as Eclipse Mosquitto are free, and public test brokers exist, but production setups need their own secured broker.
- With the MQTT Server extension, a Peakboard Box runs a broker itself, which saves a separate server in small setups.

On this blog, we've explored many projects that use MQTT to communicate between Peakboard apps and sensors and other hardware and software entities. MQTT is a nice and easy option to couple all these entities together. Especially because there's no need for the entities to "know" each other. They just submit their messages to an MQTT broker or subscribe to messages from the broker.

The downside of MQTT is that we need an MQTT broker. So even when there's only one sensor and one Peakboard application, we need an additional server to exchange the MQTT messages.

In this article, we'll explore an easy way to turn a Peakboard Box into a fully functional MQTT broker. So in a simple scenario with one sensor and one Peakboard application, no additional server is necessary. The sensors connect directly to a Peakboard Box that exposes an MQTT broker endpoint. This way, we can avoid the set-up of a separate MQTT server.

If scenarios get more complex (e.g. 5 sensors and multiple boxes with bidirectional message exchange), we must carefully evaluate if this technique still makes sense. For a good, robust architecture, it might be better to switch back to the traditional, separate MQTT server, and not rely on a single Box.

## What is an MQTT broker?

An MQTT broker, also called an MQTT server, is the central hub of every MQTT setup. MQTT works with publish and subscribe: clients such as sensors, machines or Peakboard applications never send messages to each other directly. A client publishes a message to a topic on the broker, and the broker forwards it to every client that has subscribed to that topic. Senders and receivers only need to know the broker, not each other.

Besides forwarding messages, the broker takes care of a few more jobs:

- **Quality of service:** it acknowledges messages according to QoS level 0, 1 or 2 and resends them if needed.
- **Retained messages:** it keeps the last message of a topic and hands it to every new subscriber right away.
- **Last will:** it publishes a predefined message when a client disconnects unexpectedly, for example to show that a machine went offline.
- **Security:** it checks user names and passwords or client certificates and controls which client may read or write which topics.

By default, brokers listen on port 1883 for unencrypted connections and on port 8883 for connections secured with TLS.

## Popular MQTT brokers compared

There are many MQTT brokers, from small open source servers to clustered enterprise platforms:

| Broker | Type | Typical use |
|---|---|---|
| Eclipse Mosquitto | Open source, lightweight | Single server or Raspberry Pi, test setups and small to medium installations |
| EMQX | Open source edition and commercial enterprise edition | Large clustered installations with many connections |
| HiveMQ | Open source community edition, commercial enterprise edition and cloud service | Industrial and enterprise installations |
| Peakboard Box with the MQTT Server extension | Extension for the Peakboard runtime | A few sensors and one Peakboard application, without a separate server |

For production, a dedicated broker such as Mosquitto on its own server is the usual choice. The rest of this article shows the smallest possible setup: a Peakboard Box that runs the broker itself.

## Install and use the MQTT Server extension

To set up an MQTT broker alongside the Peakboard application, we use the MQTT Server extension, which can be installed directly from the extension pane when creating a new data source:

![Add data source dialog in Peakboard Designer with the MQTT Server extension marked in the extensions list for installing](/assets/2025-02-21/010.png)

The MQTT server only needs to know which port to listen to for incoming connections---by default, it's 1883. To complete the configuration, we must click the reload button. The output of the data source can be used to display the current state of the sever: `Init` or `Running`.

![Peakboard MQTT Server data source with port 1883 in the properties and the server state Init in the preview](/assets/2025-02-21/020.png)

The server needs a start command to open the endpoint for external connections. That's why we set up a timer that runs once. This timer event calls the `start` function of the MQTT Server data source.

![Peakboard timer script that runs once and calls the start function of the MQTT Server data source with Building Blocks](/assets/2025-02-21/030.png)

When Peakboard attempts to open a TCP/IP port to the outside world for the first time, it will trigger the Windows firewall. So, you need to allow Peakboard to open the port:

![Windows Defender Firewall alert asking to allow the Peakboard ExtensionKit process to open the MQTT port on the Box](/assets/2025-02-21/040.png)

## Configure a button to send MQTT messages

For our example MQTT-enabled sensor, we use a [Shelly button](/mqtt/mqtt-button/). Each time the button is pressed, a JSON string is sent to the dedicated MQTT broker. In our example, the MQTT broker is the Peakboard Box. So, we put the IP address of the Box in the **Server** field of the Shelly button web configuration.

![Shelly button web configuration with MQTT enabled and the IP address of the Peakboard Box as server on port 1883](/assets/2025-02-21/050.png)

## Build the Peakboard app

For the MQTT source, we choose `localhost` as the MQTT broker address. So when the Peakboard application is running, the broker can always be reached as `localhost`. We also subscribe to the MQTT node where the Shelly button is submitting its events to. 

![Peakboard MQTT data source with localhost as broker and a subscription to the input event topic of the Shelly button](/assets/2025-02-21/060.png)

The rest of the application displays the current status of the MQTT server and the JSON string sent by the button.

![Peakboard Designer screen of the test cockpit showing the MQTT server state and the last message from the button](/assets/2025-02-21/070.png)

## Result and conclusion

The following screenshot shows the result after a button press. As you can see in the JSON string, the type is `S`, which means that the button has been pressed only once for a short moment.

![Peakboard test cockpit after a button press with the MQTT server running and the JSON event S from the Shelly button](/assets/2025-02-21/080.png)

## More MQTT articles

The [Shelly Button1](/mqtt/mqtt-button/) used in this example is covered in its own article, and storing MQTT messages over time is shown in [historizing MQTT messages with Hub Flows](/peakboard-hub/hub-flows/historize-mqtt-messages/). What MQTT is and which articles cover it is collected on our [MQTT](/mqtt/) page, and the MQTT data source itself is described on the [Peakboard MQTT page](https://www.peakboard.com/en/data-connection/mqtt).
