---
layout: post
title: "Integrating Node-RED and Peakboard - Part II - Sending Alerts to a Peakboard application"
seo_title: "Sending alerts from Node-RED to a Peakboard application"
description: "Node-RED can push alerts to a Peakboard application: we prepare the box, build a flow that sends an HTTP request and show the alert on the Peakboard screen."
date: 2024-04-08 01:00:00 +0200
tags: api mqtt
image: /assets/2024-04-08/title.png
read_more_links:
  - name: How to install node-red on Windows
    url: https://nodered.org/docs/getting-started/windows
  - name: Node-RED main website
    url: https://nodered.org/
  - name: Part I - Real-time calculator
    url: /data-integration/node-red/calculator/
  - name: Part II - Sending Alerts to an Peakboard application
    url: /data-integration/node-red/alerts/
downloads:
  - name: NodeRedAlert.pbmx
    url: /assets/2024-04-08/NodeRedAlert.pbmx
  - name: Node-RED flow used in this article
    url: /assets/2024-04-08/flow.json
redirect_from:
  - /Integrating-Node-RED-and-Peakboard-Part-II-Sending-Alerts-to-an-Peakboard-application.html
permalink: /data-integration/node-red/alerts/
---
A Node-RED flow can send an alert to a Peakboard application by calling the box over HTTP, so events detected in Node-RED appear immediately on the shop floor screen. In this second part of our [Node-RED](/data-integration/node-red/) series, we build the Peakboard app, prepare the box for external calls and create the flow that triggers the alert.

In this two-part article series, we discuss some best practices for integrating Peakboard with Node-RED applications.

Most of the time, communication between Node-RED and the outside world happens through MQTT or HTTP. We will use the HTTP option:

[Part I - Real-time calculator](/data-integration/node-red/calculator/) -
How to send information from Peakboard to Node-RED, do something with it, and then process the result in real-time.

[Part II - Sending Alerts to a Peakboard application](/data-integration/node-red/alerts/) -
How to send an alert from a Node-RED flow and visualize it in a Peakboard application.

## Goals for this article

In this article, we show how to send a message from node-RED to a Peakboard box. This is commonly used to inform a Peakboard user about some event happening in the node-RED flow.

In our example, we send an alert that consists of a message and a priority field. The message is shown in the Peakboard application, and if the priority is `A`, then the background turns red.

## Building the Peakboard app

The first thing we need in the Peakboard app is a function called `SubmitAlert`. We add two parameters to the function: `Priority` and `Message`. We also need to select **Shared function**. That way, the function can be called from outside the app, by calling an HTTP endpoint on the box. 

![Peakboard Edit function script settings for SubmitAlert with parameters Priority and Message and Shared function enabled](/assets/2024-04-08/010.png)

The canvas is pretty simple. The main element is a text field. We give it a name so that we can use it in our script later.

![Peakboard Designer Node-RED Alert screen with an N/A text field set to Used in scripting and the control name txtAlert](/assets/2024-04-08/020.png)

Let's jump into the function. The two parameters are available in the block tree on the right side. Here's what the script does:
1. When the Priority value is `A`, we make the background red. Otherwise, we make it transparent.
2. We assign the message value to the text field.
3. We return an "Alert Processed" message to the caller.

![Peakboard SubmitAlert function blocks turning txtAlert red for Priority A, setting the Message text and returning a reply](/assets/2024-04-08/030.png)

## Preparing the box

Later, we will call the HTTP endpoint of the shared function on the box. Of course, this endpoint is protected with a username and password, to prevent unauthorized calls. But we also don't want to put the box's admin credentials into the node-RED flow.

That's why we add an additional user with very limited rights to the box. This can be done in the **User and roles** section of the box administration.

![Peakboard Box settings Users and roles with an extra user in the App User role limited to the Read data and Write data rights](/assets/2024-04-08/035.png)

## Building the flow

The following screenshot shows the node-RED flow. Here's how it works.
1. A manual starting point triggers the flow (just a click, because this is just a demo).
2. A Template node creates the JSON body.
3. An `HTTP Request` node sends the request with the JSON body.

We also add Debug nodes so that we can follow the flow in the debug window, when it's executed.

![Node-RED flow sending alerts to Peakboard with Trigger Alert inject, Create JSon template, Send http Request and debug nodes](/assets/2024-04-08/040.png)

Let's look at the Template node. The JSON built here needs to submit the parameters to our shared function from earlier.

![Node-RED Edit template node Create JSon with Priority A and Message Help! The printer is on fire! for the Peakboard function](/assets/2024-04-08/050.png)

The tricky part is the `HTTP Request` node. Here's what we need to do:
1. Fill in the URL to the box endpoint for the shared function.
2. Fill the authentication credentials for the user we created earlier.
3. Add a `Content-Type` header and set it to `application/json`, so the web server of the box knows what to do with it.

![Node-RED Edit http request node posting to the Peakboard Box SubmitAlert URL with basic auth and a Content-Type header](/assets/2024-04-08/060.png)

## Action!

Here's what the flow looks like when executed. We check the log messages on the right side. It shows the JSON, and more importantly, it shows what is returned by the box. The string "Alert processed" is created by the Peakboard shared function.

![Node-RED flow after execution with debug messages showing the alert JSON and the Alert Processed reply from the Peakboard Box](/assets/2024-04-08/070.png)

Here's the result in the Peakboard app. The alert is shown, and the background is set to red because of the `A` priority.

![Peakboard Node-RED Alert screen showing the message Help! The printer is on fire! on a red background for priority A](/assets/2024-04-08/080.png)
