---
layout: post
title: "Integrating Node-RED and Peakboard - Part I - Real-time calculator"
seo_title: "Node-RED and Peakboard: a real-time calculator via HTTP"
description: "Node-RED and Peakboard talk over HTTP: Peakboard sends two values to a Node-RED flow, which calculates the result and returns it in real time."
date: 2024-03-23 12:00:00 +0200
tags: api mqtt
image: /assets/2024-03-23/title.png
read_more_links:
  - name: How to install Node-RED on Windows
    url: https://nodered.org/docs/getting-started/windows
  - name: Node-RED main website
    url: https://nodered.org/
  - name: Part I - Real-time calculator
    url: /data-integration/node-red/calculator/
  - name: Part II - Sending Alerts to a Peakboard application
    url: /data-integration/node-red/alerts/
  - name: Questions? Please post in reddit
    url: https://www.reddit.com/r/Peakboard/comments/1bnb7tm/integrating_nodered_and_peakboard/
downloads:
  - name: NodeRedCalculator.pbmx
    url: /assets/2024-03-23/NodeRedCalculator.pbmx
  - name: Node-RED flow used in this article
    url: /assets/2024-03-23/flow.json
redirect_from:
  - /Integrating-Node-RED-and-Peakboard-Part-I-Real-time-calculator.html
permalink: /data-integration/node-red/calculator/
---
Node-RED and Peakboard exchange data over HTTP or MQTT, and with HTTP a Peakboard application can send values to a Node-RED flow and process its answer right away. In this first part of our [Node-RED](/data-integration/node-red/) series, we build a flow that receives two numbers, calculates the result and returns it to a Peakboard calculator in real time.

In this two-part article series, we discuss some best practices for integrating Peakboard with Node-RED applications.

Most of the time, communication between Node-RED and the outside world happens through MQTT or HTTP. We will use the HTTP option:

[Part I - Real-time calculator](/data-integration/node-red/calculator/) -
How to send information from Peakboard to Node-RED, do something with it, and then process the result in real-time.

[Part II - Sending Alerts to a Peakboard application](/data-integration/node-red/alerts/) -
How to send an alert from a Node-RED flow and visualize it in a Peakboard application.

## Goals for this article

In this article, we build a Peakboard application that does the following:
1. Take in two numbers from the user.
2. Submit the two numbers to a Node-RED flow, which will add the numbers and return the sum.

The purpose of this exercise is to understand how to use Peakboard to submit and receive information from Node-RED.

## Building the Node-RED flow

The following screenshot shows the flow we're using. Here's what the flow does:
1. An `HTTP In` node receives the call.
2. A Function node adds the two numbers from the JSON payload of the call.
3. A Template node creates the response.
4. An `HTTP Response` node returns the response to the caller.

We also add Debug nodes so that we can follow the flow in the debug window, when it's executed.

![Node-RED flow for Peakboard with post /Add HTTP In node, Add X and Y function, JSON template, debug and HTTP response nodes](/assets/2024-03-23/010.png)

The `HTTP In` node listens at the `/Add` URL:

![Node-RED Edit http in node dialog with method POST and URL /Add as the endpoint called by the Peakboard calculator app](/assets/2024-03-23/020.png)

The Function node adds the two numbers, `X` and `Y`. It creates a third attribute in the payload, `result`, to hold the result:

![Node-RED Edit function node Add X and Y with On Message code adding payload X and Y into payload.result for Peakboard](/assets/2024-03-23/021.png)

The actual response is created with a Template node. It's a simple JSON object which has a `Result` property that points to the result we created in the last step:

![Node-RED Edit template node Turn Result into JSon building a JSON object with the Result property for the Peakboard app](/assets/2024-03-23/022.png)

The `HTTP Response` node doesn't need any additional configuration. It simply returns the payload to the caller:

![Node-RED Edit http response node named Return HTTP Response with empty status code and headers returning data to Peakboard](/assets/2024-03-23/023.png)

## Building the Peakboard app

The Peakboard app is super simple. There are two text fields for the input, a button that sends the request, and a text field for the output. We also make sure to give the text fields proper names, so we can use them in scripting.

![Peakboard Designer Node-RED Calculator screen with X and Y text boxes, Add button and result text box named txtResult](/assets/2024-03-23/030.png)

The actual script consists of two steps:

1. Call the HTTP endpoint of the Node-RED flow.
2. Concatenate the strings to build a proper JSON object with the two numbers from the text fields, `X` and `Y`.

Here's what the JSON looks like:

{% highlight json %}
{
    "X": 36,
    "Y": 42
}
{% endhighlight %}

We also set the `Content-Type` header to `application/json`. Otherwise, the flow won't know that we're sending a JSON object.

The call returns the JSON response. Here's what it looks like:

{% highlight json %}
{
    "Result": 78
}
{% endhighlight %}

To extract the result from the response, we use a JSON path block, and address the `Result` attribute. The value is put into the text field we prepared earlier.

![Peakboard Building Blocks script sending txtX and txtY as JSON via POST to the Node-RED /Add URL and reading Result](/assets/2024-03-23/040.png)

## Conclusion

Here's the application in action, along with the debug window in Node-RED:

![Peakboard Node-RED Calculator in action adding Number 1 with value 36 and Number 2 with value 42 to show the result 78](/assets/2024-03-23/result.gif)

![Node-RED debug window with three payload messages for X 36, Y 42 and Result 78 after the call from the Peakboard app](/assets/2024-03-23/050.png)

