---
layout: post
title: "How to measure the heartbeat of a fridge - Best practice for handling continuous sensor data"
seo_title: "Measuring fridge power consumption with a Shelly plug"
description: "We measure the power consumption of a fridge with a Shelly plug every five seconds, store the values on the Peakboard Box and show the curve in a chart."
date: 2023-08-02 12:00:00 +0200
tags: hardware
image: /assets/2023-08-02/title.png
read_more_links:
  - name: Fun with Shelly Plug S - Switching Power on and off
    url: /hardware/shelly/plug-s/
  - name: Shelly Plug S at Amazon
    url: https://www.amazon.de/dp/B093PW6JK6?psc=1&ref=ppx_yo2ov_dt_b_product_details
  - name: Shelly Plug S API documentation
    url: https://shelly-api-docs.shelly.cloud/gen1/#shelly-button1-overview
downloads:
  - name: FridgePowerConsumptionMonitor.pbmx
    url: /assets/2023-08-02/FridgePowerConsumptionMonitor.pbmx
redirect_from:
  - /How-to-measure-the-heartbeat-of-a-fridge-Best-Practice-for-handling-continious-sensors-data.html
permalink: /hardware/shelly/power-consumption/
---
To measure power consumption continuously, a Peakboard application polls the status API of a Shelly plug every five seconds and appends each value with a timestamp to a table variable that is stored on the Peakboard Box. In this article, we use this pattern to record the power curve of a fridge and show it in a chart, a best practice for any continuous sensor data.

With a regular fridge, you can gain insights into the power consumption of everyday household appliances. Today, we will look at how to measure and visualize the power consumption of a fridge, using Peakboard.

To take the measurements, we use the same Shelly plug we that we discussed a couple of months ago. Please make sure to have read and understood [that article](/hardware/shelly/plug-s/), because some basic knowledge about Shelly and its API is required to understand what we are doing today.

## Preparing and filling the data structure

In Peakboard, the data source is a JSON call to the Shelly status API that is runs every 5 seconds. Please check the old article mentioned above for details. We set the _Reload Interval_ to 5 seconds.

![Peakboard JSON data source MyPlug with periodic reload every 5 seconds calling /status on the Shelly plug at 192.168.0.88](/assets/2023-08-02/005.png)

For the visualization, we store the data in a local table. To be more precise, we use a table-like variable.

The table only has two columns: _TS (String)_ is the time stamp, and _Power (Number)_ is the current power value. We also tick the _Store variable value on the Peakboard box_ setting. That way, when the box is restarted, the previous data will still be there, and isn't lost.

![Peakboard list variable LatestData with columns TS (String) and Power (Number) and Store variable value on the Peakboard Box](/assets/2023-08-02/010.png)

The next thing we need to add is a standard time source. That way, the current time will be available to us when we process a data point later.

![Peakboard Edit time data dialog for the MyTime data source with format yyyyMMddHHmmss and the UTC+01:00 Berlin time zone](/assets/2023-08-02/020.png)

Here's the most important part: the _Refreshed_ script of our JSON data source. It consists of two major steps:

1. Add the latest data point to our local table. We do this by using the _power_ element of the JSON output, as well as the timestamp provided by the time source.
2. Check the number of elements in the table. If the number exceeds 1000, the first element (which is the oldest) will be deleted.

![Peakboard Refreshed script of MyPlug adding power and timestamp to LatestData and removing row 0 once the list reaches 1000](/assets/2023-08-02/030.png)

With this kind of pattern, the local table will always have the last 1000 data points. With a refresh rate of 5 seconds, the table will hold 1000 x 5 = 5000 sec = roughly 1,5 hours of data. So we can visualize what happened in he last 1,5 hours.

## Visualizing the data

To visualize the data, we use a regular area chart. We put the power consumption on the y-axis. On the right side, we add a small table of the last 20 data points and a tile with the current value. Feel free to download the [pbmx](/assets/2023-08-02/FridgePowerConsumptionMonitor.pbmx) to find out more details.

![Peakboard Designer Fridge Heartbeat screen with a spline area chart, current power tile and a table bound to ResortLatestData](/assets/2023-08-02/040.png)

## The result

Here, you can see what our dashboard looks like, with a typical LG fridge with two doors. We can clearly see the periods of cooling (with high power consumption) and the periods when the fridge is idle (with low power consumption).

We can also see that the power consumption varies within a cooling period, which is probably related to the fridge's internal processes. Initially, more power is needed to get the compressor to an efficient working state.

At the end of the cooling periods, we can also see that the power consumption goes up for a couple of seconds, in a needle-like peak, before it drops down into idle. Can anyone explain this?

![Peakboard Fridge Heartbeat dashboard with an area chart of fridge cooling cycles up to 128 W and a table of recent values](/assets/2023-08-02/050.png)
