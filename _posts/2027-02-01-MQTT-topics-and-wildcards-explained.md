---
layout: post
title: "MQTT topics and wildcards explained"
description: "MQTT topics explained: how topic levels work, how the wildcards + and # match many topics at once, and what a clear topic structure for a plant looks like."
date: 2023-03-01 00:00:00 +0000
tags: mqtt
image: /assets/2027-02-01/title.jpg
image_header: /assets/2027-02-01/title.jpg
bg_alternative: true
read_more_links:
  - name: MQTT QoS levels explained
    url: /mqtt/mqtt-qos/
  - name: MQTT broker explained
    url: /mqtt/mqtt-broker/
  - name: Other MQTT topics
    url: /mqtt/
faq:
  - q: What is an MQTT topic?
    a: "An MQTT topic is a text string that labels every message, such as plant1/line2/press/temperature. Publishers send messages to a topic, subscribers tell the broker which topics they want, and the broker forwards each message to every matching subscriber. Topics are not created in advance; a topic exists as soon as a client publishes to it."
  - q: How do MQTT wildcards work?
    a: "Wildcards are only allowed in subscriptions. The plus sign + matches exactly one topic level, so plant1/+/press/temperature receives the press temperature of every line. The hash sign # matches all remaining levels and must be the last character, so plant1/line2/# receives every message from line 2."
  - q: Are MQTT topics case sensitive?
    a: "Yes. MQTT topics are case sensitive, so plant1/Line2 and plant1/line2 are two different topics. Spaces are allowed as well and count as part of the name, so a consistent spelling in lower case without spaces avoids subscriptions that silently receive nothing."
permalink: /mqtt/mqtt-topics/
---
An MQTT topic is a text string such as `plant1/line2/press/temperature` that labels every message: publishers send to a topic, subscribers register for topics, and the broker forwards each message to every subscriber whose topic filter matches, using the wildcards `+` for one level and `#` for all remaining levels.

**Key takeaways**

- Topics are hierarchical, with levels separated by a slash, and they exist as soon as a client publishes to them.
- Topics are case sensitive, and spaces count as part of the name.
- The wildcard `+` matches exactly one level and `#` matches all remaining levels; both are only allowed in subscriptions.
- A clear structure such as site, area, line, machine and value keeps a growing plant manageable and makes wildcards useful.

## What is an MQTT topic?

Every MQTT message carries a topic. The topic tells the [MQTT broker](/mqtt/mqtt-broker/) who is interested in the message: the broker compares the topic with the topic filters of all subscriptions and forwards the message to every client with a matching filter. The publisher does not know who receives its messages, and the subscriber does not know who sends them. The topic is the only link between them.

Topics are not configured on the broker. A temperature sensor that publishes to `plant1/line2/press/temperature` creates this topic with its first message, and a dashboard can subscribe to it before or after that.

## Rules for MQTT topics

| Rule | Example |
|---|---|
| Levels are separated by a slash | `plant1/line2/press/temperature` has four levels |
| Topics are case sensitive | `Line2` and `line2` are two different topics |
| Spaces are allowed and count as part of the name | `line 2` and `line2` are two different levels |
| A leading slash creates an empty first level | `/plant1` and `plant1` are two different topics |
| Topics starting with `$` are reserved for the broker | `$SYS/broker/clients/connected` |
| `+` and `#` are not allowed when publishing | Only subscriptions use wildcards |

Technically, almost any UTF-8 string is a valid topic. In practice, lower case, no spaces and no leading slash avoid most of the mistakes that lead to subscriptions that receive nothing.

## MQTT wildcards: + and #

A subscription does not have to name a single topic. Two wildcards let one subscription receive many topics at once:

| Topic filter | Matches | Does not match |
|---|---|---|
| `plant1/line2/press/temperature` | exactly this topic | `plant1/line2/press/pressure` |
| `plant1/+/press/temperature` | `plant1/line1/press/temperature`, `plant1/line2/press/temperature` | `plant1/line2/press/die/temperature` |
| `plant1/line2/+/status` | the status of every machine on line 2 | `plant1/line2/press/die/status` |
| `plant1/line2/#` | `plant1/line2`, `plant1/line2/press/temperature` and every deeper level | `plant1/line3/press/temperature` |
| `#` | every topic except those starting with `$` | `$SYS/broker/uptime` |

The single-level wildcard `+` replaces exactly one level and can appear several times, as in `+/+/press/temperature`. The multi-level wildcard `#` must be the last character of the filter and also matches the parent level itself. Wildcards never match topics that start with `$`, so the broker statistics under `$SYS` have to be subscribed explicitly.

## A topic structure for manufacturing

A good topic structure follows the physical structure of the plant from general to specific. A common pattern is:

```
site/area/line/machine/value
```

Some topics in this structure:

| Topic | Content |
|---|---|
| `hamburg/assembly/line2/press/temperature` | Temperature of the press on line 2 |
| `hamburg/assembly/line2/press/status` | Machine status, for example `running` or `fault` |
| `hamburg/assembly/line2/counter/good` | Good parts produced on line 2 |
| `hamburg/assembly/line2/andon/request` | Andon call from line 2 |

With this structure, the wildcards become meaningful: `hamburg/assembly/+/press/status` shows the press status of every line in assembly, and `hamburg/assembly/line2/#` collects everything a line 2 dashboard needs. The same idea, applied consistently across a whole company, is the basis of the Unified Namespace.

Devices that come with their own topic scheme do not always fit into this pattern. A Shelly device, for example, publishes under `shellies/<device-id>/...`, as shown in our [Shelly temperature dashboard](/mqtt/shelly-mqtt/). In such cases, the device topic can be used as it is, or a gateway can republish the values under the plant structure.

## Topics in Peakboard

In the Peakboard MQTT data source, every row of the **Subscriptions** table holds one topic filter, and wildcards work as described above. The following screenshot from our [MQTT broker article](/mqtt/mqtt-broker/) subscribes to `shellies/shellybutton1-C45BBE6A356F/input_event/#`, so every event the Shelly button publishes below `input_event` arrives in the data source.

![Peakboard MQTT data source with a subscription whose topic filter ends in the wildcard # to receive all Shelly button events](/assets/2025-02-21/060.png)

The **Title** column gives each subscription a column name in the data source, so several topics can be shown side by side in the same table. The column **Quality of service** next to it is explained in [MQTT QoS levels 0, 1 and 2 explained](/mqtt/mqtt-qos/).

## More MQTT articles

The broker that matches topics and filters is explained in [MQTT broker explained](/mqtt/mqtt-broker/), and the delivery guarantees per subscription in [MQTT QoS levels 0, 1 and 2 explained](/mqtt/mqtt-qos/). All MQTT articles are collected on our [MQTT](/mqtt/) page, and the MQTT data source itself is described on the [Peakboard MQTT page](https://www.peakboard.com/en/data-connection/mqtt).
