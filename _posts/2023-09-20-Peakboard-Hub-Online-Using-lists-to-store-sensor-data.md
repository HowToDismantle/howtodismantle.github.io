---
layout: post
title: "Peakboard Hub Online - Use lists to store sensor data"
seo_title: "Storing sensor data in lists of Peakboard Hub Online"
description: "Peakboard Hub lists store sensor data centrally. We write air conditioner readings into a Hub Online list, read them back and aggregate them with SQL."
date: 2023-09-20 01:00:00 +0200
tags: peakboardhub hardware
image: /assets/2023-09-20/title.png
read_more_links:
  - name: Learn the basics of Peakboard Hub Online
    url: /peakboard-hub/peakboard-hub-online/
  - name: Learn the basics of reading from an OPC UA server in Peakboard
    url: /opc-ua/public-opc-ua-server/
downloads:
  - name: AirConditionerList.pbmx
    url: /assets/2023-09-20/AirConditionerList.pbmx
redirect_from:
  - /Peakboard-Hub-Online-Using-lists-to-store-sensor-data.html
permalink: /peakboard-hub/hub-lists/sensor-data/
---
A list in Peakboard Hub Online is a table on the Hub that Peakboard applications write to and read from, which makes it a simple central store for sensor data. In this article, we write the readings of an air conditioner into a Hub list with a script, read them back into tables and aggregate them with SQL. More articles are in our [Hub lists](/peakboard-hub/hub-lists/) folder.

In this article, we will learn how to use lists in Peakboard Hub Online (PBHO). We will learn how to write data to a list, how to read data from a list, and how to aggregate data from a list. The data we will use is sensor data from an air conditioner.

Here is an overview of the steps we will take:

1. **Create a new list in PBHO.**
2. **Create a data source for our air conditioner sensor data.** We learned how to do this in a [previous article](/opc-ua/public-opc-ua-server/).
3. **Create a data source for our PBHO list.** This will let us write to and read from the list.
4. **Create a script that writes new sensor data to our PBHO list.** Each time new sensor data comes in, this script will execute and write the new data to the list.
5. **Create a data source that performs data aggregation on our PBHO list, using a SQL query.** We will use a SQL query to get the maximum, minimum, and average temperature from our list.
6. **Add table controls for all three of our data sources to visualize the result.**

See [this article](/peakboard-hub/peakboard-hub-online/) to learn the basics of PBHO.

You can also download [the completed dashboard](/assets/2023-09-20/AirConditionerList.pbmx).

## Create a new list in PBHO

In PBHO, we create an empty list called `AirConditionerLogs`. We will write our sensor data to this list.

We add three columns, which correspond to the data we will get from the air conditioner:

* `Temperature` (number): the ambient temperature.
* `IsCooling` (boolean): whether the air conditioner is actively cooling or not.
* `Quality` (string): the air quality.

![Peakboard Hub Create New Variable List dialog for AirConditionerLogs with Temperature, IsCooling and Quality columns](/assets/2023-09-20/020.png)


## Create a data source for our sensor data

In Peakboard Designer, we add a new OPC UA data source for our sensor data. We call it `AirConditionerData`.

We subscribe to these three nodes:

* `Temperature`: the ambient temperature.
* `PowerConsumption`: the power consumption. We will use this to get the `IsCooling` column in our PBHO list, by checking if `PowerConsumpition` is 0.
* `Quality`: the air quality.

Finally, we change the polling rate to 5 seconds, to slow it down a bit.

![Peakboard Designer Edit OPC UA data dialog with three air conditioner subscriptions and a 5000 ms publishing interval](/assets/2023-09-20/010.png)

## Create a data source for our PBHO list

In Peakboard Designer, we add a new PBHO list data source. We call it `AirConditionerLogs`. Our Peakboard Box will use this data source to read from the PBHO list.

![Peakboard Designer Data context menu with Add data source opened and Peakboard Hub List highlighted in the data source list](/assets/2023-09-20/030.png)

Here's how we set up this data source:

1. We set the reload state to *On Startup*.  Later on, we will have a script handle the periodic reloading.
2. We click *Load lists* to load all the lists that are available in PBHO.
3. We select `AirConditionerLogs`.
4. We sort this data source by `ID`, in descending order. This gets us the newest rows first.
5. We set 5 as the maximum number of rows to fetch, since we'll only display 5 at a time in our table control.
6. We press *Load data* to see a preview of our list.

![Peakboard Add Peakboard Hub list dialog for AirConditionerLogs with On Startup reload, sort by ID and max rows set to 5](/assets/2023-09-20/040.png)


## Create a script that writes to our PBHO list

We have a data source for both our sensor data and our list. Now, we can create a script that writes the sensor data to our PBHO list.

First, we create a new refreshed script for `AirConditionerData`. This script will automatically execute each time `AirConditionerData` gets new data from the OPC UA server.

![Peakboard Designer context menu of the AirConditionerData OPC UA data source with the Edit refreshed script entry highlighted](/assets/2023-09-20/050.png)

Here is the script that we create:

![Peakboard block script adding a row with IsCooling, Quality and Temperature to the Hub list AirConditionerLogs](/assets/2023-09-20/060.png)

Each time new sensor data comes in, this script will add a new row to the PBHO list. The columns for this new row come from the columns of the new sensor data. Note that we get `IsCooling` by converting `PowerConsumption` into a boolean.

This script also reloads the PBHO list data source at the end, so that our table control will be able to see the changes.

We will also uncheck the *Execute only if data changed* box. That's because we want to record all sensor data, regardless of if it changes from the last sensor data we got.

![Peakboard Designer script editor for the AirConditionerData refreshed script with Execute only if data changed left unchecked](/assets/2023-09-20/070.png)

And with that, we have a dashboard that writes the sensor data to the PBHO list, and also reads from that list. But before we add controls to visualize everything, let's try to do some data aggregation.

{% comment %}
## Add tables for visualization

Now, we add two table controls: one for `AirConditionerData`, and one for `AirConditionerLogs`.

We can see that as new data comes in, it gets written to our list, and we read the updated list.

![Animated Peakboard dashboard with OPC UA air conditioner values on the left and new rows filling the AirConditionerLogs list](/assets/2023-09-20/080.gif)
{% endcomment %}

## Use SQL on PBHO lists

### The problem

Let's say we want to do some data aggregation on our list: we want to get the maximum, minimum, and average temperature. How can we do this?

Here's one way we could do it:

1. Remove the row limit we had in `AirConditionerLogs`, so that the entire data set is available to us.
2. Create a new dataflow on `AirConditionerLogs` that uses the *Max*, *Min*, and *Average* aggregate functions.

But this method has a few downsides. First, it downloads the entire list into our Peakboard Box, and the list can be quite large. Second, it requires our Peakboard Box to run calculations on the entire list, which again, can be quite large. Neither of these things are ideal.


### The Solution

Luckily, we can have PBHO do the data aggregation for us, and just give us the results. That way, our Peakboard Box doesn't have to do any of the calculations itself, and it only needs to download three numbers (the results). Here's how we do this.

We create a new PBHO list data source called `AirConditionerLogsAnalysis`. We click *Load lists*, like before. But this time, we will click *Select with SQL* and enter the following SQL query:

{% highlight sql %}
SELECT
  ROUND(AVG(Temperature), 2) AS AvgTemp,
  MAX(Temperature) AS MaxTemp,
  MIN(Temperature) AS MinTemp
FROM
  AirConditionerLogs
{% endhighlight %}

The table name is the name of our PBHO list: `AirConditionerLogs`.

![Peakboard Add Peakboard Hub list dialog for AirConditionerLogsAnalysis with Load lists and Select with SQL highlighted](/assets/2023-09-20/090.png)

In our script from before, we also need to append a block that reloads `AirConditionerLogsAnalysis`.


## Add table controls

After adding some table controls, here's what the final product looks like:

![Final Peakboard dashboard with OPC UA data, the AirConditionerLogs list and AvgTemp, MaxTemp and MinTemp from SQL](/assets/2023-09-20/100.png)
