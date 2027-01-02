---
layout: post
title: "MQTT QoS levels 0, 1 and 2 explained"
description: "MQTT QoS 0, 1 and 2 compared: what each quality of service level guarantees, how the handshakes work and which level fits sensor values, events and counters."
date: 2023-03-01 00:00:00 +0000
tags: mqtt
image: /assets/2027-03-22/title.jpg
image_header: /assets/2027-03-22/title.jpg
bg_alternative: true
read_more_links:
  - name: MQTT broker explained
    url: /mqtt/mqtt-broker/
  - name: MQTT topics and wildcards
    url: /mqtt/mqtt-topics/
  - name: Other MQTT topics
    url: /mqtt/
faq:
  - q: What are the three QoS levels in MQTT?
    a: "QoS 0 means at most once: the message is sent once and never confirmed. QoS 1 means at least once: the message is repeated until the receiver confirms it, so duplicates are possible. QoS 2 means exactly once: a four-step handshake makes sure the message arrives exactly one time."
  - q: Which QoS level is the right one?
    a: "It depends on what a lost or doubled message costs. For frequent sensor values, QoS 0 is enough, because the next value follows shortly. For events and alarms, QoS 1 makes sure nothing is lost, and for counters or bookings that must never be doubled, QoS 2 is the safe choice."
  - q: What is the default QoS in MQTT?
    a: "The MQTT specification does not prescribe a default, but most clients, libraries and tools use QoS 0 unless another level is set. The level is chosen separately for every publish and every subscription."
permalink: /mqtt/mqtt-qos/
---
MQTT QoS (quality of service) defines how reliably a message travels between a client and the broker: QoS 0 delivers at most once without confirmation, QoS 1 delivers at least once and can create duplicates, and QoS 2 delivers exactly once with a four-step handshake.

**Key takeaways**

- QoS 0, 1 and 2 trade reliability against packets and time: the higher the level, the more handshakes per message.
- The level is set per publish and per subscription, and a message is delivered to a subscriber with the lower of the two levels.
- QoS 1 and 2 only protect messages for clients that are offline if the session is persistent, so the broker keeps them in a queue.
- In Peakboard, the QoS of an MQTT subscription is set in the column **Quality of service** of the MQTT data source.

## What is QoS in MQTT?

MQTT runs over TCP, which already makes sure that the bytes of an open connection arrive in order. But connections break: a forklift drives out of Wi-Fi range, a gateway restarts, a broker is updated. QoS decides what happens to a message that was on its way at exactly that moment. MQTT defines three levels, and every client chooses the level for each message it publishes and for each topic it subscribes to.

QoS always applies to one hop: from the publisher to the [MQTT broker](/mqtt/mqtt-broker/), or from the broker to a subscriber. There is no end-to-end QoS from the sensor to the dashboard.

## MQTT QoS 0, 1 and 2 compared

| | QoS 0 | QoS 1 | QoS 2 |
|---|---|---|---|
| Name | At most once | At least once | Exactly once |
| Guarantee | Message can be lost | Message arrives, maybe more than once | Message arrives exactly once |
| Packets per message | 1 (`PUBLISH`) | 2 (`PUBLISH`, `PUBACK`) | 4 (`PUBLISH`, `PUBREC`, `PUBREL`, `PUBCOMP`) |
| Duplicates | No | Possible | No |
| Overhead | Lowest | Medium | Highest |
| Typical use | Frequent sensor values such as temperature or pressure | Events and alarms, such as a pressed button or a machine fault | Counters, bookings and quantities that must not be doubled |

## How the QoS levels work

### QoS 0: at most once

The sender publishes the message once and forgets it. There is no confirmation and no retry. If the connection breaks while the message is underway, the message is gone. That sounds risky, but for a temperature that is published every second, a lost value does not matter: the next one is already on its way.

### QoS 1: at least once

The sender keeps the message and waits for a `PUBACK` packet from the receiver. If the confirmation does not arrive, the sender publishes the message again with the duplicate flag set. The message cannot get lost, but if the first `PUBLISH` arrived and only the `PUBACK` got lost, the receiver gets the message twice. Applications that use QoS 1 should therefore be able to handle a message that arrives twice, for example by ignoring an event with an ID they already know.

### QoS 2: exactly once

QoS 2 adds a second round trip. The receiver confirms the `PUBLISH` with `PUBREC` and stores the packet ID. The sender answers with `PUBREL`, and the receiver releases the message to the application and closes the exchange with `PUBCOMP`. Because the receiver remembers the packet ID until the end of the handshake, a repeated `PUBLISH` is recognized and not delivered twice. The price is four packets per message and a higher latency.

## Publisher QoS and subscriber QoS

The publisher chooses the QoS for the way to the broker, and every subscriber chooses the QoS for the way from the broker with its subscription. The broker delivers each message with the lower of the two levels. If a sensor publishes with QoS 2 and a dashboard subscribes with QoS 0, the dashboard gets the message with QoS 0. If the sensor publishes with QoS 0, a subscription with QoS 2 does not make the message more reliable.

## QoS, persistent sessions and retained messages

QoS 1 and 2 also matter when a subscriber is offline. If the client connects with a persistent session (clean session off in MQTT 3.1.1, or a session expiry interval greater than zero in MQTT 5), the broker remembers its subscriptions and queues every QoS 1 and QoS 2 message that arrives in the meantime. When the client reconnects, the broker delivers the queued messages. With a clean session, or for QoS 0 messages, nothing is queued.

Retained messages are independent of this: the broker keeps the last retained message of a topic and sends it to every new subscriber, whatever the QoS level is.

## Setting the QoS in Peakboard

In the Peakboard MQTT data source, every subscription in the **Subscriptions** table has its own **Quality of service** column, next to the topic filter and the title. The values `AtMostOnce`, `AtLeastOnce` and `ExactlyOnce` stand for QoS 0, 1 and 2.

![Peakboard MQTT data source with a subscription whose Quality of service column is set to AtMostOnce, which means QoS 0](/assets/2025-02-21/060.png)

For a dashboard that shows the current values of a line, `AtMostOnce` is usually enough. For a subscription that counts pieces or triggers an action for every message, `AtLeastOnce` or `ExactlyOnce` is the better choice, and the **Clean session** checkbox in the same dialog decides whether the broker keeps messages while the Peakboard application is offline.

## More MQTT articles

How the broker that handles all these handshakes works, and how a Peakboard Box runs one itself, is shown in [MQTT broker explained](/mqtt/mqtt-broker/). How topics and wildcards decide which messages a subscription receives is covered in [MQTT topics and wildcards explained](/mqtt/mqtt-topics/). All MQTT articles are collected on our [MQTT](/mqtt/) page, and the MQTT data source itself is described on the [Peakboard MQTT page](https://www.peakboard.com/en/data-connection/mqtt).
