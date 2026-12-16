---
layout: post
title: "Cam like a Bosch - Part I - Integrate Bosch security cam AI features with Peakboard"
seo_title: "Bosch FLEXIDOME camera AI features used in Peakboard"
description: "The Bosch FLEXIDOME indoor 5100i detects people and vehicles on the camera. We use its AI object counting to show the occupancy of a parking lot in Peakboard."
date: 2024-11-09 12:00:00 +0200
tags: hardware image
image: /assets/2024-11-09/title.png
image_header: /assets/2024-11-09/title_landscape.png
read_more_links:
  - name: Peakboard Hardware Guide
    url: /hardwareguide
  - name: Bosch Cam Product Page
    url: https://www.boschsecurity.com/us/en/news/product-news/flexidome-5100i/
  - name: YouTube - Integrate a Bosch IP camera system on your dashboard
    url: https://www.youtube.com/watch?v=ztthsCF4USw&ab_channel=PeakboardEN
  - name: Cam like a Bosch - Part II - Integrate Cam Images and Streams into Peakboard Applications
    url: /hardware/cameras/camera-image-rtsp-stream/
downloads:
  - name: BoschCamParkingLot.pbmx
    url: /assets/2024-11-09/BoschCamParkingLot.pbmx
redirect_from:
  - /Cam-like-a-Bosch-Part-I-Integrate-Bosch-security-cam-AI-features-with-Peakboard.html
permalink: /hardware/cameras/bosch-camera-ai/
---
The Bosch FLEXIDOME indoor 5100i IR is a security camera with built-in AI that detects and counts objects such as people and vehicles directly on the camera. In this first part of our Bosch [camera](/hardware/cameras/) series, we configure these AI features and show the live occupancy of two rows of a parking lot in a Peakboard dashboard.

The German company Bosch offers an innovative camera called FLEXIDOME indoor 5100i IR - 8MP. Not only is it a normal security camera, but it also comes with a couple of interesting AI features for monitoring public spaces. 

The camera can detect objects that are in its view. For example, it can detect people or vehicles and do a lot of magical stuff with this information. 

In this article, we'll give a brief overview of how to configure the Bosch camera and connect it to a Peakboard application. In the [second part of this Bosch camera series](/hardware/cameras/camera-image-rtsp-stream/), we'll discuss options for integrating the camera image into a Peakboard dashboard.

There's also a nice [Youtube video](https://www.youtube.com/watch?v=ztthsCF4USw&ab_channel=PeakboardEN) that covers this topic.

The following picture highlights the problem we want to solve. It shows a bird's-eye view of a parking lot. As you can see, there are two rows of parking.

We call the upper row of parking spots Lot A, and we call the bottom row Lot B. The objective is to build a dashboard that shows the current level of occupancy for these two lots.

![Bosch FLEXIDOME camera view of a parking lot with the upper row Lot A and lower row Lot B circled for Peakboard occupancy](/assets/2024-11-09/010.png)

## Configure the camera

Every Bosch camera comes with a web interface. However, advanced settings can only be changed through a desktop application called the "Configuration Manager."

The first thing we do is add the camera to the Configuration Manager. Then, we connect the camera to an MQTT broker. In our case, we choose the Peakboard MQTT broker for the templates, but any broker will do.

![Bosch Configuration Manager MQTT tab with the Peakboard broker templates.peakboard.rocks and topic prefix TrafficControl](/assets/2024-11-09/020.png)

The real magic happens in the **VCA > Tasks** tab. Here, we can add "tasks." A task sends an MQTT message whenever a specified trigger occurs. For our project, we need two tasks: one for Lot A and one for Lot B.

![Bosch Configuration Manager VCA Tasks tab with the two tasks Lot A and Lot B and counter overlay, sending counts to Peakboard](/assets/2024-11-09/030.png)

We select a trigger for our tasks. In our case, the trigger is "Object in field."

![Bosch Create a Task dialog listing triggers like Object in field, Crossing line and Loitering for a Peakboard parking count](/assets/2024-11-09/040.png)

We then apply the task to a field in the camera's view. The following screenshot shows the task and field for Lot A. You can see the field highlighted in the camera's view.

![Bosch task configuration with Field 2 selected as a green dashed area over the upper parking row with cars for Peakboard](/assets/2024-11-09/050.png)

We also set the intersection trigger to "edge of box." That way, even if only part of a car is in the field, it still triggers the event. Of course, we could also make it so that the whole car must be in the field, but that doesn't make sense in our case.

![Bosch camera task with Intersection trigger set to Edge of box, so partly visible cars count toward Peakboard occupancy](/assets/2024-11-09/060.png)

## Configure the data source

Let's see what our task configuration looks like on the MQTT side.
The camera generates an MQTT message each time a task is triggered or changes in some way.

The following screenshot shows the topics tree for the MQTT message, which goes all the way down to the payload:

![MQTT topic tree TrafficControl RuleEngine OccupancyCounter with Lot A and Lot B payloads holding Data Count for Peakboard](/assets/2024-11-09/070.png)

Let's take a look at the Peakboard side. In the data source, we define two subscriptions with the complex topics.

We use the simple data path `Data.Count`, so it's not necessary to implement a script to get the actual value from the JSON message. The Peakboard engine does it for us and translates the JSON into a payload that can be used directly.

![Peakboard MQTT data source with LotA and LotB subscriptions using data path Data.Count, the MQTT Tester showing 6 and 5](/assets/2024-11-09/080.png)

Then, we bind a nice tile to the two values of the data source.

![Peakboard Designer Parking Lot Monitoring screen with Lot A and Lot B tiles bound to the BoschCam data source showing 6 and 5](/assets/2024-11-09/090.png)

## Result

If you take a look at the final result, you can see how well the occupancy detection works. As soon as a car enters or leaves one of the two fields, the data is adjusted and reflected in the Peakboard screen. Cars outside the lots are not counted.

![Peakboard Parking Lot Monitoring dashboard with Lot A at 5 and Lot B at 3 beside the live Bosch camera image of the lot](/assets/2024-11-09/100.png)





