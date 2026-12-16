---
layout: post
title: "Advantech WISE-4012 explained and connected to Peakboard"
description: "The Advantech WISE-4012 is a Wi-Fi I/O module with four inputs and two outputs. We read it in Peakboard via MQTT and via its REST API, without a broker."
date: 2024-10-17 12:00:00 +0200
tags: hardware mqtt api
image: /assets/2024-10-17/title.png
read_more_links:
  - name: Wise 4012 operating manual
    url: https://www.digimax.it/media_import/INDUSTRIAL%20PC/ADVANTECH/IoT%20-%20INTERNET%20OF%20THINGS/WISE-4012/WISE-4012_MAN_001.pdf
  - name: Unleashing the ICP DAS ET-2254 with MQTT and Peakboard
    url: /hardware/io-modules/icp-das-et-2254/
downloads:
  - name: Wise4012TestBoard.pbmx
    url: /assets/2024-10-17/Wise4012TestBoard.pbmx
redirect_from:
  - /I-O-Lets-go-Understanding-the-Advantech-WISE-4012-module-and-use-Peakboard-to-do-some-magic-with-it.html
permalink: /hardware/io-modules/advantech-wise-4012/
---
The Advantech WISE-4012 is a Wi-Fi I/O module with four inputs that work as analog or digital channels and two digital outputs; the same steps apply to its variant WISE-4012E. In this article, we configure the module and read it in Peakboard twice: via [MQTT](/mqtt/) and via its REST web service, which needs no MQTT broker.

In the past few weeks, we've discussed two I/O modules provided by ICP DAS: the [ET-2254](/hardware/io-modules/icp-das-et-2254/) and the [U-7560M](/hardware/io-modules/icp-das-u-7500/). In this article, we'll take a look at the Advantech WISE-4012. This module provides a network connection via Wi-Fi. It offers two digital-only outputs and four analog/digital inputs.

We will look at the traditional way of communicating with MQTT, as well as an alternative method: The REST webservice. Depending on your use case, REST may be better than MQTT, because no MQTT broker is needed.

![Advantech WISE-4012 Wi-Fi I/O module with four universal inputs and two digital outputs, read by Peakboard via MQTT](/assets/2024-10-17/010.png)

## Module Configuration

The Wise-4012 comes with a typical interface for configuring the module. Under the **Cloud** tab, there is an option to activate MQTT connectivity and provide a broker for sending and receiving messages. The actual message consists of a single JSON string that covers all inputs and outputs.

![WISE-4012 Cloud Configuration using the Peakboard MQTT broker templates.peakboard.rocks on port 1883 with SSL disabled](/assets/2024-10-17/020.png)

Under **I/O Status**, we can set the four analog/digital inputs to either analog or digital. In our case, we use channel 1 for analog input.

![WISE-4012 IO Status UI Setting tab with channel 1 set to AI mode and channels 0, 2 and 3 as DI, prepared for Peakboard](/assets/2024-10-17/030.png)

The **AI** tab tells us if there's already a real value on the analog input. This provides insight into the current measured at the input.

![WISE-4012 AI status gauge for channel 1 showing 7.1590 V in the +/- 10 V range, the analog value later read by Peakboard](/assets/2024-10-17/040.png)

## MQTT access

Here's what the incoming JSON looks like:

{% highlight json %}
{
  "s": 1,
  "t": "2024-08-08T17:48:21Z",
  "q": 192,
  "c": 0,
  "di1": true,
  "di3": false,
  "di4": false,
  "do1": true,
  "do2": false,
  "ai2": 7158.464,
  "ai_st2": 1
}
{% endhighlight %}

 The following screenshot shows how to configure the MQTT data source on the Peakboard side. We use a data path to access the information inside the JSON. The actual values are translated directly into the columns of the output table, so there's no need to process the JSON. The data source does it automatically.

![Peakboard MQTT data source AdvantechMQTT with subscriptions using data paths t, ai2, di1 and do1, MQTT Tester shows values](/assets/2024-10-17/050.png)

Let's discuss the other direction. In our [test board](/assets/2024-10-17/Wise4012TestBoard.pbmx), there are two buttons for switching the output on and off.

![Peakboard Designer Wise 4012 Test Board with time stamp, AI2, DI1 and DO1 values plus Switch DO1 on and off buttons](/assets/2024-10-17/060.png)

Let's take a look at how to send the MQTT message. We're re-using the MQTT connection from the data source.

The topic is `Advantech/74FE488E8B86/ctl/do1`. It's made up of the serial number, followed by `ctl`, followed by the output channel name.

The JSON we send is pretty simple:
* `{"v":true}` to switch the output on.
* `{"v":false}` to switch the output off.

![Peakboard Building Block publishing the JSON v true to the MQTT topic Advantech/74FE488E8B86/ctl/do1 to switch an output](/assets/2024-10-17/070.png)

## Webservice and JSON

Besides the traditional MQTT connectivity, the Wise-4012 also offers REST endpoints to check the state of the input channels and set the output channels.

For the digital input, we use the `http://<MyServer>/di_value/slot_0` endpoint. The following screenshot shows the JSON data source and the structure that is returned. We use the `DIVal[0]` path to access the first channel and get its value.

![Peakboard JSON data source calling /di_value/slot_0 on the WISE-4012 with the Select JSON path dialog choosing DIVal 0](/assets/2024-10-17/080.png)

The endpoints for the analog inputs have `/ai_value/` instead of `/di_value/`.  So `http://<MyServer>/ai_value/slot_0` returns the JSON with the analog input data.

![Peakboard JSON data source calling /ai_value/slot_0 with the AIVal 1 path selected and analog channel 1 values in preview](/assets/2024-10-17/090.png)

To set the value of an output, we use the endpoint `http://<MyServer>/do_value/slot_0` and submit the JSON string `{"DOVal":[{"Ch":0,"Val":1}]}`. This is similar to the MQTT message we used earlier. It's very important to use the `PATCH` verb to submit the message. A regular `PUT` won't do the trick. Here's the Building Block script that performs the call:

![Peakboard Building Block sending a PATCH request to the do_value endpoint with body DOVal Ch 0 Val 1 via AdvantechREST](/assets/2024-10-17/100.png)

## Result and conclusion

Being able to use both MQTT and REST is a great feature of the Wise-4012. However, the following video shows a downside. Since MQTT is an event based protocol, any change in value is transferred and processed immediately.

On the other hand, getting input values via REST works by sending a pull request every few seconds. So when you need precise, real-time input, MQTT is a better choice. If a couple of seconds of lag is acceptable, REST might be easier, because no MQTT broker is needed.

![Peakboard Wise 4012 Test Board comparing MQTT and REST panels with AI2 and DI1 values and Switch DO1 on and off buttons](/assets/2024-10-17/result.gif)
