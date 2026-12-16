---
layout: post
title: "Cam like a Bosch - Part II - Integrate Cam Images and Streams into Peakboard Applications"
seo_title: "Camera images and RTSP streams in Peakboard applications"
description: "Two ways to show a camera picture in Peakboard: a web image that refreshes regularly, or a live RTSP stream. We compare both with a Bosch security camera."
date: 2024-12-11 12:00:00 +0200
tags: hardware
image: /assets/2024-12-11/title.png
image_header: /assets/2024-12-11/title_landscape.jpg
read_more_links:
  - name: Cam like a Bosch - Part I - Integrate Bosch security cam AI features with Peakboard
    url: /hardware/cameras/bosch-camera-ai/
  - name: Peakboard Hardware Guide
    url: /hardwareguide
  - name: Bosch Cam Product Page
    url: https://www.boschsecurity.com/us/en/news/product-news/flexidome-5100i/
  - name: YouTube - Integrate a Bosch IP camera system on your dashboard
    url: https://www.youtube.com/watch?v=ztthsCF4USw&ab_channel=PeakboardEN
  - name: Bosch Guide for using RTSP
    url: https://community.boschsecurity.com/varuj77995/attachments/varuj77995/bt_community-tkb-video/241/1/RTSP%20usage%20with%20Bosch%20Video%20IP%20Devices.pdf
  - name: How to request a RTSP multicast stream from a BOSCH IP camera?
    url: https://community.boschsecurity.com/t5/Security-Video/How-to-request-a-RTSP-multicast-stream-from-a-BOSCH-IP-camera/ta-p/16494
downloads:
  - name: BoschCamParkingLot.pbmx
    url: /assets/2024-11-09/BoschCamParkingLot.pbmx
redirect_from:
  - /Cam-like-a-Bosch-Part-II-Integrate-Cam-Images-and-Streams-into-Peakboard-Applications.html
permalink: /hardware/cameras/camera-image-rtsp-stream/
---
A camera picture gets into a Peakboard application in two ways: as a still web image that is reloaded at a fixed interval, which saves bandwidth, or as a live RTSP stream for scenes that change within seconds. In this second part of our Bosch [camera](/hardware/cameras/) series, we embed both and explain which one fits which use case.

A couple of weeks ago, we discussed how to use the Bosch security cam to [monitor the occupancy level of a parking lot](/hardware/cameras/bosch-camera-ai/). In today's article, we'll discuss how to integrate the camera image into a Peakboard application.

There are two different methods:
* Regularly download and refresh a web image.
* Use the RTSP stream from the camera.

By embedding a web image rather than a stream, we reduce the technical complexity and network bandwidth. But the best choice is determined by the use case.

For monitoring a parking lot and its occupancy, the web image is the best choice, because the situation doesn't change within seconds. Refreshing the image every minute is sufficient for the viewer.

The story is different when we monitor moving traffic or even a machine with moving parts. Here, the use of streaming makes much more sense, because we want to give new information to the viewer immediately.

## Embed the camera picture

To embed the Bosch cam image, we use a web page control. In the URL field, we enter the URL of the image.

To authenticate against the source, we enter our credentials into the URL, just in front of the IP address or server name: `UserName:Password@ServerName/...`. Here's an example for our current demo environment:

{% highlight url %}
http://service:Peakboard_2023@192.168.20.152/snap.jpg?JpegCam=1
{% endhighlight %}

We can set the refresh time in seconds, as a control property. No need for any programming to manage the automatic refresh.

![Peakboard Designer web page control showing a Bosch camera snapshot of the parking lot with the snap.jpg URL and refresh time](/assets/2024-12-11/010.png)

## Configure the stream

Before we use the camera stream in our application, we need to configure it carefully. It's important to set the stream resolution and the frame rate to reasonable values. In our case, 512x288 pixels at 6 FPS (frames per second) is totally sufficient.

The default values are often ridiculously high (Full HD or even 4K resolution with frame rate of 30 FPS). This unnecessarily wastes bandwidth and could even cause the stream to fail, if the network can't handle the bandwidth.

The Bosch cam comes with 4 streaming endpoints to support 4 different stream settings. This screenshot shows our configuration as the second stream:

![Bosch FLEXIDOME indoor 5100i IR Encoder Streams page with stream 2 set to 512x288 at 6 fps for the Peakboard RTSP video](/assets/2024-12-11/020.png)

## Embed the stream in Peakboard

To embed the stream in the video control of our Peakboard application, we use a similar URL to the web image option, but with a different protocol. For streaming, we use [RTSP](https://en.wikipedia.org/wiki/Real-Time_Streaming_Protocol). Actually, all professional-grade cameras support this protocol.

The `inst` parameter defines the stream endpoint, as configured in the back end (in our case, it's stream endpoint 2), along with the username and password:

{% highlight url %}
rtsp://service:Peakboard_2023@192.168.20.152/?inst=2.
{% endhighlight %}

In case we want some more metadata to be displayed directly in the stream (e.g. the recognized types of vehicles), we can use the parameters `meta` and `vcd`. Then, the URL would look like this:

{% highlight url %}
rtsp://service:Peakboard_2023@192.168.20.152/?inst=2&meta=1&vcd=1
{% endhighlight %}

To find out more about the parameters and their usage, see the [PDF documentation](https://community.boschsecurity.com/varuj77995/attachments/varuj77995/bt_community-tkb-video/241/1/RTSP%20usage%20with%20Bosch%20Video%20IP%20Devices.pdf).

![Bosch FLEXIDOME indoor 5100i IR Encoder Streams page with stream 2 set to 512x288 at 6 fps for the Peakboard RTSP video](/assets/2024-12-11/020.png)

## Result

Here's the result of our demo board for the parking lot. You can see that the quality of the static image is actually better than the stream, because we configured the stream with a very low resolution.

![Peakboard Parking Lot Monitoring dashboard with Lot A at 10 and Lot B at 6 plus the Bosch camera still image and RTSP stream](/assets/2024-12-11/result.png)
