---
layout: post
title: "Data Deep Dive - Techniques for Mastering Complex JSON and understand that Global Warming is real"
seo_title: "Processing complex JSON in Peakboard with climate data"
description: "Complex JSON in Peakboard: we load decades of daily climate data from Climate Reanalyzer, flatten the deeply nested JSON and show the warming trend in a chart."
date: 2024-05-10 00:00:00 +0200
tags: api basics
image: /assets/2024-05-10/title.png
read_more_links:
  - name: Taming JSON - How to use JPath in Peakboard scripts
    url: /development/lua/jpath/
  - name: Climate Reanalyzer
    url: https://climatereanalyzer.org
downloads:
  - name: ClimateTemperatureChart.pbmx
    url: /assets/2024-05-10/ClimateTemperatureChart.pbmx
redirect_from:
  - /Data-Deep-Dive-Techniques-for-Mastering-Complex-JSON-and-understand-that-Global-Warming-is-real.html
permalink: /data-integration/complex-json/
---
Deeply nested JSON that seems unmanageable at first can be processed in Peakboard by loading it as a JSON data source and flattening the nested arrays into rows step by step. In this article, we use daily surface temperatures since 1940 from Climate Reanalyzer, turn the JSON into a table and show in a chart how clearly the climate is warming. More APIs are in our [data integration](/data-integration/) folder.

Climate change and global warming are real, and anyone who digs into the numbers and facts is often shocked by how clear and obvious it is. We will discuss this in today's article. We will also learn a nice approach for processing JSON data that seems almost unmanageable at first.

The data we will use comes from a website called [Climate Reanalyzer](https://climatereanalyzer.org/), which is run by the University of Maine. It makes raw weather data---especially historic climate data---available to the public.  [Here](https://climatereanalyzer.org/clim/t2_daily/?dm_id=world), you can find some information about the daily surface temperature in the Northern Hemisphere, since 1940.

## The data

The actual data we want is available at this URL:

{% highlight url %}
https://climatereanalyzer.org/clim/t2_daily/json/era5_world_t2_day.json
{% endhighlight %}

The data is a JSON array, where each object in the array contains the temperature data for a particular year or range of years. Each object has the following fields:

* `data_source`: the source for the temperature data.
* `name`: the year or years of the temperature data. Some objects contain the average weather data over multiple years. In this case, `name` will look something like `1979-2000 avg`.
* `data`: an array that contains the temperature for each day. The index of the element corresponds to the day of the year. So the zeroth element is the temperature for the first day of the year (January 1), and the 364th element is the temperature for the last day of the year (December 31)---assuming it's not a leap year.

The following is what the first element of the array looks like. This object contains the temperature data for 1940 (the screenshot only shows up to day four).

![Climate Reanalyzer JSON for Peakboard with the first array object holding data_source ERA5, name 1940 and daily data values](/assets/2024-05-10/011.png)


And here's the raw data:

![Raw Climate Reanalyzer JSON for Peakboard with one object per year from 1940 and long arrays of daily surface temperatures](/assets/2024-05-10/010.png)

It's worth mentioning that the `data` array for the current year (2024) still has 365 entries, but the days in the future are `null`:

![Climate Reanalyzer JSON object for the year 2024 loaded in Peakboard with daily temperatures followed by null for future days](/assets/2024-05-10/020.png)

Here's an object that contains the average weather data between 1990 and 2020:

![Climate Reanalyzer JSON for Peakboard with the object named 1991-2020 avg marked, holding the average daily temperatures](/assets/2024-05-10/030.png)

## Build the data source

Now, let's go into Peakboard and build a JSON data source that takes in the weather data from Climate Reanalyzer.

To choose the year of the data, we set the path to point to the element in the array that we want. Let's set this first data source to 2024.

Because each year is one array entry, and the data starts in 1940 at index 0, the year 2024 is at index 84. So, we set the path to point to the `data` field of the object at index 84.

You can also use the button with the 3 dots to have Peakboard Designer show a hierarchical outline of the data. Sometimes, it can be tricky to find the right path.

The actual output is the temperature array.

![Peakboard JSON data source MyClimate2024 reading era5_world_t2_day.json with the data path of index 84 and a preview](/assets/2024-05-10/040.png)

To use the data in a chart, we need to beautify it a bit by using a data flow.

First, we give the unknown column a better name: `Temperature`.

Next, we add a column for the actual data. There's a small Lua script behind the column generation. To calculate the date, it takes `January 1, 2023` and adds the index of the row. It returns only the day and month. The year is already determined by the data source itself.

![Peakboard dataflow Temperature2024 with Add column dialog for Date, a Lua script adding the row index to January 1, 2023](/assets/2024-05-10/050.png)

Next, we turn the data type of the temperature into a number.

![Peakboard dataflow Change column data type dialog converting the Temperature column from String to Number with default 0](/assets/2024-05-10/060.png)

We also filter out the `0` values. We don't need them anymore.

![Peakboard dataflow Filter step with an advanced filter keeping only rows where Temperature is greater than 0](/assets/2024-05-10/070.png)

## Building the chart

We add three data sources:

* One for the average of the years 1990-2020.
* One for 2023.
* One for 2024.

The data flows are always the same. The only thing that changes is the path of the JSON data source.

To visualize the data, we use a line chart with three series. Each of them point to a different data source. If the data was prepared well, binding the chart to the data is straightforward.

![Peakboard dataflow Temperature2024 with Add column dialog for Date, a Lua script adding the row index to January 1, 2023](/assets/2024-05-10/050.png)

## Result and conclusion

The following screenshot shows the result of the project we built. We learned two main points:

1. Even if the initial JSON looks messy, it's easy to get the data into a shape where it can be easily handled. Even if it's tempting to bind the raw data directly to a chart, it's important to clean it first: give the column proper names, turn the values into proper data types, etc. All that work pays off in the end.
2. Climate change and global warming are real. Everyone is encouraged to download the PBMX and play around with the data. The way the surface temperature is changing is so obvious and clear that there should be no discussions. [Climate Reanalyzer](https://climatereanalyzer.org/) offers a wide variety of other data to play around with.

![Peakboard line chart Daily Average Temperature comparing the 1991-2020 average with 2023 and 2024, both clearly higher](/assets/2024-05-10/result.png)


