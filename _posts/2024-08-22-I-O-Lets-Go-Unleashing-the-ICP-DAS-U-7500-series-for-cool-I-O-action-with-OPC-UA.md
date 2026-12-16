---
layout: post
title: "I/O, Let's Go - Unleashing the ICP DAS U-7500 series for cool I/O action with OPC UA"
seo_title: "ICP DAS U-7500 series connected to Peakboard via OPC UA"
description: "The ICP DAS U-7560M from the U-7500 series offers six inputs and six relays over OPC UA. We connect it to Peakboard directly, without an MQTT broker in between."
date: 2024-08-22 12:00:00 +0200
tags: hardware mqtt opcua
image: /assets/2024-08-22/title.png
read_more_links:
  - name: I/O, Let's go - The hitchiker's guide to I/O devices 
    url: /hardware/io-modules/io-devices-guide/
  - name: ICP DAS U-7560 website
    url: https://www.icpdas.com/en/product/U-7560M
  - name: ICP DAS U-7000 Documentation
    url: https://www.icpdas.com/web/product/download/iiot/ua/u-7000/document/user_manual/ua-io_user_manual_en.pdf
downloads:
  - name: ICP-DAS-U-7560-OPC-UA.pbmx
    url: /assets/2024-08-22/ICP-DAS-U-7560-OPC-UA.pbmx
redirect_from:
  - /I-O-Lets-Go-Unleashing-the-ICP-DAS-U-7500-series-for-cool-I-O-action-with-OPC-UA.html
permalink: /hardware/io-modules/icp-das-u-7500/
---
The ICP DAS U-7500 series are I/O modules with a built-in [OPC UA](/opc-ua/) server, so Peakboard connects to them directly and gets ready-to-use scalar values without an MQTT broker or JSON parsing. In this article, we connect the U-7560M with six digital inputs and six relay outputs and discuss the limit on the number of clients that OPC UA devices usually have.

In a [previous article](/hardware/io-modules/icp-das-et-2254/), we discussed an I/O module made by the Taiwan-based company ICP DAS. In today's article, we will discuss another I/O module from the U-7500 series: the [U-7560](https://www.icpdas.com/en/product/U-7560M). It has 6 digital inputs and 6 relay outputs. The main difference is that it supports OPC UA as the standard way of connecting to it.

When we use MQTT to access I/O modules, we always need some kind of MQTT broker in the middle. This is not the case with OPC UA. When using OPC UA, we can connect Peakboard directly to the I/O device. Additionally, OPC UA doesn't need to process any kind of JSON stream, or whatever the I/O module sends via MQTT. In OPC UA, the correct scalar value is always sent, and it can be used without further processing.

But there is one disadvantage to consider: The OPC UA device usually comes with a natural limit for the number of clients. When an input event needs to be distributed over more than 4 or 5 clients, the OPC UA host could be undersized. This results in unreliable behavior. In this case, MQTT might be the smarter choice.

![ICP DAS U-7560M Ethernet I/O module with PoE, six digital inputs IN0 to IN5 and six relay outputs RL0 to RL5 for Peakboard](/assets/2024-08-22/010.png)

## Configure the U-7560

The U-7560 comes with a web interface, like other ICP DAS products. Because we want to focus on OPC UA, we need to make sure that OPC UA access is enabled. The following screenshot shows that you can enable anonymous login, certificate login, and user/password login:

![ICP DAS UA I/O web interface OPC UA Setting with port 48010, anonymous and username password login enabled for Peakboard](/assets/2024-08-22/020.png)

In the **Module Setting** tab, we can fine tune the 6 digital inputs and 6 relay outputs. The OPC UA description is shown in the OPC UA metadata and can make it easier for the OPC UA client to find the right input and output.

![ICP DAS I/O Setting with digital input IN0 given the OPC UA description Light Barrier and counter preset 0 for Peakboard](/assets/2024-08-22/030.png)

## Set up Peakbard data source

On the Peakboard side, we gain access to the module through the typical OPC UA access. We input the IP address and select anonymous authentication.

On the right side, you can see the OPC UA metadata structure. In our case, we subscribe to the `IN0` input and the `IN0_counter` counter. The description we defined for that input (in the web interface) also appears here.

In our example, we assume we're processing the events of a light barrier. So we use the built-in counter as an easy way to get counting functionality. We don't need to implement a counter from scratch.

![Peakboard Edit OPC UA data for opc.tcp://192.168.20.81:48010, anonymous login, node IN0 with description Light Barrier](/assets/2024-08-22/040.png)

The following screenshot shows a test app that displays the state of the input channel and the current value of the counter. The input value has a boolean data type.

![Peakboard Designer IPC DAS U-7560M Test Cockpit with input channel 0 value False, counter 1127 and a Reset Counter button](/assets/2024-08-22/050.png)

To reset the counter to its predefined initial value (usually 0), we write to a special OPC UA node with Building Blocks. The I/O module offers a node called `ns=2;s=U-7560M.IN0_CounterClear`. If this node is set to `true`, then the counter is reset. To find the ID of a node, we can use the node subscription dialog from the data source windows. All the OPC UA node metadata is shown there.

![Peakboard OPC UA write value building block setting NodeID ns=2;s=U-7560M.IN0_CounterClear to True to reset the counter](/assets/2024-08-22/060.png)

## Set the output

Setting an output channel works similarly to resetting a counter: We write to a node. For output 0, we use the node `ns=2;s=U-7560M.RL0`. We set it to 1 to turn the channel on, and we set it to 0 to turn it off.

![Peakboard Set Output to ON button script writing 1 to the OPC UA node ns=2;s=U-7560M.RL0 to switch relay output channel 0](/assets/2024-08-22/070.png)

## Conclusion

Using OPC UA over MQTT is straightforward because there is no JSON parsing necessary, as shown in this article. The data processing is done in a type-safe way without any special knowledge about the source. We just use OPC UA metadata to set up the connectivity.  

