---
layout: post
title: "Real-Time Factory Gossip - Peakboard to Slack"
description: "Slack messages from Peakboard: we create a Slack app with an incoming webhook and let a Peakboard application post machine alerts into a Slack channel."
date: 2025-10-26 05:00:00 +0000
tags: api
image: /assets/2025-10-26/title.png
image_header: /assets/2025-10-26/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Slack Apps
    url: https://api.slack.com/apps
  - name: How to use incoming webhooks
    url: https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks
downloads:
  - name: SendSlackMessage.pbmx
    url: /assets/2025-10-26/SendSlackMessage.pbmx
redirect_from:
  - /Real-Time-Factory-Gossip-Peakboard-to-Slack.html
permalink: /data-integration/notifications/slack/
---
Peakboard posts messages to a Slack channel through an incoming webhook of a Slack app, a URL that accepts a JSON message with a simple HTTP call. In this article, we create the Slack app and webhook and build a Peakboard application that sends alerts from a welding machine to the channel. More channels are in our [notifications](/data-integration/notifications/) folder.

A lot of Peakboard applications circle around communication with the outside world. In today's article, we will discuss to send Slack messages from your Peakboard application. A typical example would be to be connected to a machine, for example, by OPC UA, and then process this information, and then  generate alerts and send it to Slack. 

So what we're going to do today is first we set up an app in the Slack settings and then in the second step we will use a Peakboard application to trigger an incoming webhook to send a message to a channel. Let's assume the Peakboard application is talking to a welding machine and sends certain alerts to Slack.

## Setting up the Slack App

Before we can post messages to a Slack channel, we need to set up a Slack app first. Setting up a Slack app can be done under this [link](https://api.slack.com/apps). 

First, we create a new app from scratch. 

![Slack Apps page with Create New App and the Create an app dialog with the From scratch option for the Peakboard integration](/assets/2025-10-26/slack-create-app-from-scratch.png)

Then we give it a name and connect it to our Slack workspace. Besides the name, it's always a good idea to also upload an icon to make it more beatiful. 

![Slack Name app and choose workspace dialog with the app name Welding Machine X4812-C12 for messages from Peakboard](/assets/2025-10-26/slack-app-name-and-workspace.png)

On the left side, we click on incoming webhooks and enable these incoming webhooks. Then we have the option to create a new webhook and copy the generated URL to the clipboard. 

![Slack app settings with Activate Incoming Webhooks switched On and a webhook URL for the channel machinealerts for Peakboard](/assets/2025-10-26/slack-enable-incoming-webhooks.png)

## Building the Peakboard app

In our application, we place a text box and a button on the screen, and it's important to give the text box a name so we can use it later in our script. 

![Peakboard Designer with the My Text text box named txtMessageText and the Send Alarm Message to Slack button below it](/assets/2025-10-26/peakboard-app-text-box-setup.png)

The following screenshot shows how to call the webhook with the Building Blocks. We just use an HTTP Call Building Block. We use HTTP POST call method. The actual body is relatively simple because we only transport our message: `{ "text": "My Message" }`. The message is replaced with the actual content of the user message by using a placeholder building block. 

![Peakboard Building Blocks HTTP POST to the Slack webhook URL with a JSON text body filled from the txtMessageText text box](/assets/2025-10-26/peakboard-http-call-webhook-setup.png)

## result

The next two screenshots show the result in action. First, we type in the message we want to send and then send the message. 

![Peakboard application with the message Machine is on fire! Please act now!! typed in above the Send Alarm Message button](/assets/2025-10-26/peakboard-send-message-interface.png)

The incoming webhook is triggered and that generates the message in the Slack channel that we have defined when creating the app earlier in the Slack settings. 

![Slack channel machinealerts showing the message Machine is on fire! posted by the Welding Machine app from Peakboard](/assets/2025-10-26/slack-channel-message-result.png)

Under this [link](https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks) we can find the documentation of the procedure we just used. It's  possible to use lot of other formatting options to enrich the messages we send to Slack. 