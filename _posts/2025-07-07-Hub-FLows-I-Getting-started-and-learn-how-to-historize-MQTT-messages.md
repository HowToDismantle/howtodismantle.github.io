---
layout: post
title: "Hub Flows I - Getting started and learning how to historize MQTT messages"
seo_title: "Peakboard Hub Flows explained: historizing MQTT messages"
description: "Peakboard Hub Flows run logic on the Hub server instead of a box. We explain the idea and build a first flow that stores MQTT temperature messages in a list."
date: 2025-07-07 00:00:00 +0000
tags: hubflows
image: /assets/2025-07-07/title.png
image_header: /assets/2025-07-07/title_landscape.png
bg_alternative: true
read_more_links:
  - name: All articles about Hub Flows
    url: /peakboard-hub/hub-flows/
  - name: Hub Flows on Youtube
    url: https://youtu.be/sFPEHCre3QE
downloads:
  - name: TemperatureFlow.pbfx
    url: /assets/2025-07-07/TemperatureFlow.pbfx
redirect_from:
  - /Hub-FLows-I-Getting-started-and-learn-how-to-historize-MQTT-messages.html
permalink: /peakboard-hub/hub-flows/historize-mqtt-messages/
---
Peakboard Hub Flows are Peakboard logic that runs on the Hub server without a screen, so tasks that should run centrally and continuously no longer need a box. In this first part of our [Hub Flows](/peakboard-hub/hub-flows/) series, we explain the idea, build a flow that writes MQTT temperature messages into a Hub list, deploy it and monitor it.

Peakboard has always focused on UI-centric, local applications---unlike other systems like Tulip or Mendix. With Peakboard, all the processing happens on a local device (a Box or a BYOD instance), so you don't need to have a central server or a cloud to host your applications. This is a big advantage over the alternative solutions, and it's one of the main reasons why so many companies and developers choose Peakboard.

But there *are* some use instances where it makes sense to have a central server host an application. That's why the Peakboard development team recently launched *Peakboard Hub Flows*. 

This article is the first in a series of articles that explain how to use Hub Flows. This article serves as a starting point and explains all the basic information about Hub Flows that you need to know. We will use a Hub Flow to historize MQTT messages in a Hub list.

Here's an overview of the topics we'll cover in this series:

1. [Getting started and learning how to historize MQTT messages](/peakboard-hub/hub-flows/historize-mqtt-messages/)
2. [Cache Me If You Can - Data Distribution and caching for SAP Capacity Data](/peakboard-hub/hub-flows/sap-capacity-data/)
3. [One PLC to Feed Them All: Using Peakboard Flows to Share and Distribute Siemens S7 Values](/peakboard-hub/hub-flows/siemens-s7-values/)
4. [Peakboard Flows in Production: Asynchronous SAP Confirmation Processing](/peakboard-hub/hub-flows/sap-confirmation-processing/)
5. [Condense, Archive, Optimize: Use Hub Flows to Pre-Aggregate and Archive High-Volume Transaction Data](/peakboard-hub/hub-flows/archive-transaction-data/)

## Understand the idea of Hub Flows

To build a Hub Flow, you use the Peakboard Designer. And to host and run a Hub Flow, you use Peakboard Hub. Before you build a Hub Flow, you must first connect Peakboard Designer to a Peakboard Hub instance.

Starting with Peakboard Designer version 4, there's a new project type called a *Flow project*:

![Peakboard Designer start screen with the Project buttons New design project, New Flow project, Open file and Open from Hub](/assets/2025-07-07/005.png)

A Flow project doesn't have screens, because Hub Flows don't have UIs. But, Flow projects do share many similarities with regular Designer projects:
* Flow projects use data sources and dataflows to retrieve and process data from connected systems.
* Flow projects use functions (either LUA code or with Building Blocks) for complex application logic
* Flow projects use Hub Flows to coordinate actions and to control the application. Unlike standard Designer projects, data sources, dataflows, and functions are never executed automatically. And there are no automatic reload scripts. So you always need a Hub Flow to trigger actions. This makes Hub Flows the sole tool for defining and coordinating what a Flow project does and under what conditions.

The final thing you need to know about is the role of Hub lists. You can use Hub lists just like a regular table, to store and read data. And it's particularly easy to store data in Hub lists, within a Flow project. There's built-in functionality to store data into Hub lists that come from data sources or dataflows. We'll take a look at, later in this article. 

## Historize temperature data Hub Flows

For our first example project, we will build and deploy a Hub Flow that historizes temperature data. To get started, we open Peakboard Designer and select *New Flow project*.

### Temperature data source

First, we create an MQTT data source to accept a temperature value. The temperature values come from a [Shelly sensor](/mqtt/shelly-mqtt/). We discussed how this works in previous article, so we won't go into the details here.

As you can see, our MQTT data source is subscribed to a single MQTT node, which is what provides the temperature:

![Peakboard Edit MQTT data dialog for MyTemperature on test.mosquitto.org with a Shelly temperature topic, tester at 28.6](/assets/2025-07-07/010.png)

### Timestamp dataflow

We want to add a timestamp to our temperature value. To do this, we add a dataflow to our data source. The dataflow contains two steps:
1. Add a column with the current time stamp.
2. Change the order of the columns to have the timestamp appear before the temperature. This looks a little bit nicer.

![Peakboard dataflow MyTemperatureWithTS adding a TS column from DateTime in the format yyyy.MM.dd HH:mm:ss](/assets/2025-07-07/020.png)

### Build the Hub Flow

Finally, we build our Hub Flow:
1. Create a new Hub Flow.
2. Add a trigger. We want our Hub Flow to run every time a new MQTT message is sent by our Shelly sensor and received by our data source. So, the trigger is the list refresh of our data source.
3. Add the steps for the Hub Flow:
    1. Load our timestamp dataflow. Remember that in Flow projects, dataflows are not triggered automatically. That's why we have to manually run the dataflow here, inside the Hub Flow. This step gives us the temperature and timestamp data.
    2. Store the output of the dataflow in a Hub list. There's no more work to do in this step, because the Hub Flow automatically creates and names the Hub list, using metadata.

![Peakboard Hub Flow UploadTemperature with a List trigger on MyTemperature, a Load list step and an Append output step](/assets/2025-07-07/030.png)

## Deploy and monitor the Hub Flow

To deploy and activate our Hub Flow, we click the **Upload** button:

![Peakboard Designer dialog after clicking Upload showing Creating and uploading Flow package and Flow successfully deployed](/assets/2025-07-07/040.png)

To monitor the Hub Flow, we open the Peakboard Hub portal. Then, we click on the *Hub Flows* tab and select our Hub Flow. We see the results the last execution, and we can also look through the log entries. The green status icons means that our last incoming MQTT message was successfully processed:

![Peakboard Hub Flows page for UploadTemperature with three green flow steps List, LoadList and OutputToList and Project Logs](/assets/2025-07-07/050.png)

To view our temperature data, we click on the *Lists* tab. There, we can see the automatically generated list, along with all the data that has been uploaded to it so far. This shows how, with Hub Flows, we don't need to manually create lists to store our data in---the Hub Flow does that for us automatically.

![Peakboard Hub Lists page with the automatically created Flow list MyTemperatureWithTS holding two TS and Temperature rows](/assets/2025-07-07/060.png)

## Result and conclusion

You've just finished out first Hub Flow walkthrough, and you now understand all the basic Hub Flow concepts. We can use traditional elements like data sources and dataflows, and then use Hub Flows to put everything together and handle the application logic. To store the data, we use a built-in function that uploads the data to a Hub list.

