---
layout: post
title: "All Aboard the API Express - Peakboard Meets Deutsche Bahn"
seo_title: "Deutsche Bahn departures via API on a Peakboard board"
description: "A train departure board in Peakboard: we load departures from the open DBF API for Deutsche Bahn and format them with dataflows and conditional formatting."
date: 2025-05-28 03:00:00 +0200
tags: api
image: /assets/2025-05-28/title.png
image_landscape: /assets/2025-05-28/title_landscape.png
bg_alternative: true
read_more_links:
  - name: DBF
    url: https://dbf.finalrewind.org/
downloads:
  - name: DBDepartures.pbmx
    url: /assets/2025-05-28/DBDepartures.pbmx
redirect_from:
  - /All-Aboard-the-API-Express-Peakboard-Meets-Deutsche-Bahn.html
permalink: /data-integration/rest-api/deutsche-bahn-api/
---
The DBF API is an unofficial, open source API that returns the arrival and departure times of Deutsche Bahn trains for any German station. In this article, we use it to build a departure board in Peakboard and show how to process the API payload with dataflows and format delays with conditional formatting. More APIs are in our [REST API](/data-integration/rest-api/) folder.

On this blog, we've introduced many different APIs and explained how to use them in Peakboard. Today, we'll be looking at the [DBF API](https://dbf.finalrewind.org). This is an unofficial API that returns the arrival and departure times of trains in Germany. The API's backend is open source, and you can learn more about it by checking out the [GitHub repo](https://github.com/derf/db-fakedisplay).

We'll use this API to build an app that shows all the train departures of a German city, just like a departure board in a train station. The greater goal of this article is to explain how to process an API payload and display a formatted version of the data, using dataflows and conditional formatting.

## The API call

The API endpoint looks like this:
```url
https://dbf.finalrewind.org/<xxx>.json
```
We replace `<xxx>` with the station name. To get the right station name, we use the search tool on the [DBF website](https://dbf.finalrewind.org/):

![DBF website station search with stuttgart typed and Stuttgart Hbf selected to get the station name for the Peakboard API call](/assets/2025-05-28/010.png)

If the station name contains a space, we replace the space with `%20`, in our endpoint. So the endpoint for the Stuttgart main station, "Stuttgart Hbf," looks like this:
```url
https://dbf.finalrewind.org/Stuttgart%20Hbf.json
```

In Peakboard, we create a new JSON data source for our endpoint. We set the station name dynamically, with a variable:

![Peakboard JSON data source Departures on dbf.finalrewind.org with code-defined URL path and a preview of Stuttgart Hbf trains](/assets/2025-05-28/020.png)

## Process the data

To process the data from the API, we use a dataflow. First, we filter out all cancelled trains, by checking if the `isCancelled` column is equal to 0:

![Peakboard dataflow DF_Departures with a Filter step keeping only trains where isCancelled equals 0 to drop cancellations](/assets/2025-05-28/030.png)

Then, we remove all the columns that we don't need. We also rename the last column from "Unknown" to "train," because it contains the names of the trains.

![Peakboard dataflow DF_Departures after Remove columns and Rename column with destination, platform, departure and train names](/assets/2025-05-28/040.png)

Finally, we filter out all the trains that don't have a scheduled departure time. We do this by checking if the `scheduleDeparture` column is not the empty string.

![Peakboard dataflow DF_Departures with a second Filter step removing rows where scheduledDeparture is an empty string](/assets/2025-05-28/050.png)

## Build the display

To create the actual display, we use a styled list with some text boxes and images. For more details, download the [PBMX](/assets/2025-05-28/DBDepartures.pbmx).

![Peakboard Designer styled list Departures Stuttgart Hbf bound to DF_Departures with the Edit template dialog for one row](/assets/2025-05-28/060.png)

Most of the logic is done through conditional formatting. This screenshot shows how we use a different icon for long distance and local trains:

![Peakboard Conditional formatting rule S on the train icon setting Data / Resource to S_Bahn_png when Type equals S](/assets/2025-05-28/070.png)

## Result

The following screenshot shows the final result, with all the different colors and other functions for visualizing the information. It's a great example of how you can format your data without writing a single line of code!

![Finished Peakboard departure board Departures Stuttgart Hbf with times, delays, S-Bahn line colors, train icons and platforms](/assets/2025-05-28/080.png)
