---
layout: post
title: "It's Christmas - time to look back"
description: "Our 2025 year in review: Hub Flows from the first steps to production patterns, the Peakboard Hub API, SAP up to BTP, hardware and the jump to Peakboard 4.1."
date: 2025-12-21 01:00:00 +0200
tags: basics
image: /assets/2025-12-21/title.png
image_header: /assets/2025-12-21/title_landscape.png
redirect_from:
  - /Its-Christmas-time-to-look-back.html
permalink: /basics/year-in-review/2025/
---
2025 was the best year for Peakboard so far, and in this year in review, we look back at the articles published on this blog: the Hub Flows series from first steps to production-ready patterns, the Peakboard Hub API, SAP from inventory to BTP, hardware and sensors, Office 365, extensions and the jump to Peakboard 4.1. The previous review is [2024](/basics/year-in-review/2024/), the following one is [2026](/basics/year-in-review/2026/).

Dear readers, wherever you are in the world: 2025 is almost over! So, let's take a step back and reflect on all the articles that we published this year. So many topics and so many new ideas. This has been the best year for Peakboard (at least so far)!

## Hub Flows enter the scene

If this blog had a mascot for 2025, it would probably be a little Hub Flow diagram scribbled on a napkin. The powerful Hub Flows feature came out earlier this year. And on this blog, we spent an entire series turning background automation from "cool idea" into actual production-ready patterns:
* We started with the basics of Hub Flows in [Hub Flows I](https://how-to-dismantle-a-peakboard-box.com/peakboard-hub/hub-flows/historize-mqtt-messages/).
* Then, we immediately dived into the SAP world in [Hub Flows II](https://how-to-dismantle-a-peakboard-box.com/peakboard-hub/hub-flows/sap-capacity-data/).
* From there, we showed how one PLC can feed an entire factory, in [Hub Flows III](https://how-to-dismantle-a-peakboard-box.com/peakboard-hub/hub-flows/siemens-s7-values/).
* Next, we worked on asynchronous SAP confirmation queues in [Hub Flows IV](https://how-to-dismantle-a-peakboard-box.com/peakboard-hub/hub-flows/sap-confirmation-processing/).
* And finally, we tackled high-volume telemetry with pre-aggregation and archiving in [Hub Flows V](https://how-to-dismantle-a-peakboard-box.com/Hub-Flows-V-Condense%2C-Archive-Optimize-Use-Hub-Flows-to-Pre-Aggregate-and-Archive-High-Volume-Transaction-Data.html).

With this series, we built a toolbox of robust, reusable, and production-ready Hub Flow patterns for real-world factories.

## Peakboard Hub API everywhere

Another big topic that we covered this year is the Peakboard Hub API. We showed what is possible when you treat your Hub like a fully-programmable control plane, and not just an admin dashboard:
* In [Cracking the code - Part II](https://how-to-dismantle-a-peakboard-box.com/peakboard-hub/hub-api/remote-functions/), we used the Hub API to send alarms to Peakboard Boxes from outside the local network.
* Then, we went full Python in [Sssslithering Through APIs](https://how-to-dismantle-a-peakboard-box.com/peakboard-hub/hub-api/python/), where we turned the Hub into a playground for scripts, tables, and ad-hoc SQL over lists.
* In [Building an Azure Logic App to Access Peakboard Boxes](https://how-to-dismantle-a-peakboard-box.com/peakboard-hub/hub-api/azure-logic-app/), we bridged Microsoft's cloud-based workflows with shop-floor Peakboard Boxes.
* And in [Cracking the code - Part III](https://how-to-dismantle-a-peakboard-box.com/peakboard-hub/hub-api/lists/), we explained how to treat Hub lists like a lightweight database.
* Finally, in [Revealing Peakboard Hub List Data in your Power BI Dashboards](https://how-to-dismantle-a-peakboard-box.com/microsoft-365/power-bi/hub-lists/), we piped Hub list data into BI dashboards---turning the Hub API into the central backbone between cloud services, factory apps, and analytics.

## SAP: from inventory to BTP

Of course, no year is complete without a couple of SAP articles! This year was a little different, however. Rather than looking at individual SAP connectors, we instead focused on how to make SAP, in general, behave nicely in a hybrid, Hub-centric architecture:
* In [How to handle SAP Inventory](https://how-to-dismantle-a-peakboard-box.com/sap/mi05/), we replaced a paper-based physical inventory process with a MI05 workflow that uses a tablet app to talk to BAPIs directly.
* In [SAP Integration Suite and Peakboard Hub](https://how-to-dismantle-a-peakboard-box.com/sap/sap-integration-suite/), we showed how SAP BTP and Integration Suite fit in a future where everything is cloud-based, and Peakboard Hub is just another peer in the cloud landscape.
* In [SAP Hana Meets Peakboard](https://how-to-dismantle-a-peakboard-box.com/sap/sap-hana-odbc/) we showed how to talk to SAP Hana directly through ODBC. 
* In [Mission RFC Possible](https://how-to-dismantle-a-peakboard-box.com/sap/custom-function-modules/), we explained how to wrap classic RFCs in modern HTTP endpoints, with Integration Suite.

## Hardware, sensors, and an army of printers

On the hardware side, 2025 was the year of *things that blink, beep, or spit out labels*:
* In [Getting started with label printing](https://how-to-dismantle-a-peakboard-box.com/hardware/printing/seiko-slp720rt/), we explained the basics of label printing with Peakboard.
* In [Mastering Bixolon SRP-Q300 Series](https://how-to-dismantle-a-peakboard-box.com/hardware/printing/bixolon-srp-q300-esc-pos/), we took a deep dive into ESC/POS, a command language for label printers.
* In [How ZPL Turns Your Bixolon XD5-40 printer into a Label Wizard](https://how-to-dismantle-a-peakboard-box.com/hardware/printing/bixolon-xd5-40-zpl/), we went all-in on label printing.
* In [Pick-by-Light System with Captron and Peakboard](https://how-to-dismantle-a-peakboard-box.com/hardware/pick-by-light/), we explored pick-by-light systems, as part of intralogistics.
* In [Building a Smart Dashboard for Tracking Temperature and Humidity](https://how-to-dismantle-a-peakboard-box.com/mqtt/shelly-mqtt/), we revisited Shelly devices with a more mature, production-ready dashboard.
* In [Transform Your Peakboard Box into an MQTT Server](https://how-to-dismantle-a-peakboard-box.com/mqtt/mqtt-broker/), we explained how to turn a Peakboard Box into a hub for sensors and gadgets.

## Office 365, extensions, and a 4.1-sized jump

The last major topic we covered this year was *everything around the Box.* That is, the things that make Peakboard feel like a complete factory digitization platform, and not just a single tool.

We released a bunch of articles about Office 365:
* In [Getting started with the new Office 365 Data Sources](https://how-to-dismantle-a-peakboard-box.com/microsoft-365/office-365-data-sources/), we moved collaboration data closer to the shop floor.
* In [Reading and writing SharePoint lists with Graph extension](https://how-to-dismantle-a-peakboard-box.com/microsoft-365/sharepoint/lists-graph-extension/), we extended the Graph approach.
* In [SharePoint Lists in Beast Mode](https://how-to-dismantle-a-peakboard-box.com/microsoft-365/sharepoint/lists-office-365-data-source/), we pushed list automation further.
* In [Building a Next-Gen Continuous Improvement Board](https://how-to-dismantle-a-peakboard-box.com/microsoft-365/microsoft-to-do/), we took a more process-driven perspective.

We also released two articles aimed at developers:
* In [Plug-in, Baby - The Basics](https://how-to-dismantle-a-peakboard-box.com/development/extensions/basics/), we gave an introduction on how to create custom extensions for Peakboard.
* In [Writing and Querying Time Series Data with Peakboard](https://how-to-dismantle-a-peakboard-box.com/data-integration/bi/influxdb-tutorial/), we shared a clean, reuseable pattern for time-series workloads.

All of this culminated in the [Peakboard 4.1 release overview](https://how-to-dismantle-a-peakboard-box.com/administration/releases/peakboard-4-1/), where we went over all the new features in Peakboard 4.1. This includes BACnet, AI helpers, the new drawing tool, improved debugging, and smarter Hub internals.

Altogether, this topic turned 2025 into the year where Peakboard grew horizontally just as much as it grew vertically---broader integrations, richer platform features, and a much more powerful toolbox for the people who build with it.

## See you next year

Finally, here's a poem to end us off:

*Boxes sleep, screens go dim.*  
*Dashboards dream of a festive hymn.*  
*Cables coiled and Flows tucked tight---*  
*Have a very merry Christmas, and may next year be just as bright!*

To all our readers out there, enjoy the holidays and see you next year!

Love, Michelle

![Smiling woman in a black band T-shirt holding a Peakboard sign in front of a lit Christmas tree for the 2025 year in review](/assets/2025-12-21/title.png)


