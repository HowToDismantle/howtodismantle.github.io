---
layout: post
title: "Peakboard Hub Online - Bring the boxes into the cloud"
seo_title: "Connecting Peakboard Boxes to Peakboard Hub Online"
description: "Peakboard Boxes managed from the cloud: we connect a box to the cloud and add it to Peakboard Hub Online, where it can be managed and monitored centrally."
date: 2023-09-27 12:00:00 +0200
tags: peakboardhub
image: /assets/2023-09-27/title.png
read_more_links:
  - name: Learn the basics of Peakboard Hub Online
    url: /peakboard-hub/peakboard-hub-online/
redirect_from:
  - /Peakboard-Hub-Online-Bring-your-boxes-into-the-cloud.html
permalink: /peakboard-hub/peakboard-hub-online-boxes/
---
A Peakboard Box joins Peakboard Hub Online in two steps: the box is connected to the cloud, and then it is added to the Hub, where it can be managed and monitored from anywhere. In this article, we go through both steps. The basics of Hub Online are in our [beginners' guide](/peakboard-hub/peakboard-hub-online/).

In this article, we will learn how to add a Peakboard Box to Peakboard Hub Online (PBHO). That way, we'll be able to manage and monitor the Box in PBHO.

Here is an overview of the steps we will take:

1. **Connect the Box to the cloud.** This will allow PBHO to connect to the Box.
1. **Add the Box to PBHO.**

See [this article](/peakboard-hub/peakboard-hub-online/) to learn the basics of PBHO.


## Connect the Box to the cloud

In order for PBHO to connect to the Peakboard Box, we first need to connect the Box to the cloud.

So, we go to Peakboard Designer and open the Peakboard Box settings.

![Peakboard Designer toolbar with the Peakboard Box settings button circled between the theme and Peakboard Edge buttons](/assets/2023-09-27/010.png)

Then, we select our Peakboard Box. We go to the *General* tab, and click on the cloud icon under *Cloud Connection*. Now, our Box is connected to the cloud.

Finally, we copy the *Cloud ID*. We will need it later.

![Peakboard Box Settings General tab for PBR1004 with the Cloud Connection toggle and the copy button for the Cloud ID marked](/assets/2023-09-27/020.png)


## Add the Box to PBHO

Now, we can add the Peakboard Box to PBHO.

First, we open PBHO and go the *Peakboard Boxes* tab. Then, we click on *Add Peakboard Box*.

![Peakboard Hub Online Boxes Overview with the Peakboard Boxes menu entry and the Add Peakboard Box button circled in red](/assets/2023-09-27/030.png)

Next, we enter the cloud ID from before. Then, we enter the credentials of a user with sufficient permissions. (Check the *Users and roles* tab in Peakboard Designer to view all users.) Finally, we click *Save*.

Now, our Box has been added to PBHO. When we refresh the page and click on our Box, we can see all sorts of information about our Box, as well as controls for managing it.

![Peakboard Hub Online detail page of the Box PBR1004 with Box Information, network status, version 3.4.1.0.8 and Log Files](/assets/2023-09-27/040.png)