---
layout: post
title: "2026 in Review - The Year the Box Left the Box"
description: "Our 2026 year in review: 48 articles on Peakboard LINK, vibe coding, SAP, hardware and UI, plus the releases 4.2, 4.3, 4.4 and Hub 2.3 at a glance."
date: 2023-03-01 00:00:00 +0000
tags: basics
image: /assets/2026-12-21/title.jpg
image_header: /assets/2026-12-21/title.jpg
read_more_links:
  - name: Year in review 2025
    url: /basics/year-in-review/2025/
  - name: Year in review 2024
    url: /basics/year-in-review/2024/
  - name: All Peakboard releases
    url: /administration/releases/
faq:
  - q: "Which Peakboard versions came out in 2026?"
    a: "We covered three versions of Peakboard in 2026: 4.2 in February, 4.3 in June and 4.4 in September. Peakboard Hub 2.3 followed in November."
  - q: "What was the biggest change for Peakboard in 2026?"
    a: "For us, it was Peakboard LINK. An application no longer needs a Peakboard Box or a Windows machine next to the screen; it runs on the Hub server, and any browser can show and operate it."
  - q: "What is new for AI in Peakboard since 2026?"
    a: "Since Peakboard 4.3, Peakbot generates complete applications from a description in plain words. Since Hub 2.3, Peakboard Hub also offers an MCP server, so an AI assistant can see boxes, lists and variables."
permalink: /basics/year-in-review/2026/
---
In 2026, we published 48 articles on this blog, and in this year in review, we look back at all of them: Peakboard LINK and the Hub, vibe coding and AI, SAP, hardware and OPC UA, UI design, Microsoft 365, and the three releases 4.2, 4.3 and 4.4. The previous review is [2025](/basics/year-in-review/2025/).

**Key takeaways**

* Peakboard applications now run in the browser with Peakboard LINK, without a box next to the screen.
* AI arrived twice: as vibe coding in the Designer, and as an MCP server in the Hub.
* SAP was the topic of the autumn, with six articles on Kanban, documents, time entries and missing parts.
* The whole blog now exists in German, too.

Dear readers, wherever we meet this year: the last shift of 2026 is almost over. For years, this blog has been about dismantling a box. And then, in October, the box was suddenly gone. The application kept running anyway. So let's get a hot drink and look at how that happened, and at everything else we unscrewed along the way.

## The releases at a glance

Four releases set the pace this year. Each one has its own overview article:

| Release | Our article | Highlights |
|---|---|---|
| [Peakboard 4.2](/administration/releases/peakboard-4-2/) | February | Parameterized data flows, nested styled lists, camera integration, OPC UA functions |
| [Peakboard 4.3](/administration/releases/peakboard-4-3/) | June | Vibe coding, custom components, code editor tabs, Base64 images |
| [Peakboard 4.4](/administration/releases/peakboard-4-4/) | September | Projects as tabs, STEP control for 3D CAD models, remote data debugger |
| [Peakboard Hub 2.3](/peakboard-hub/hub-2-3/) | November | Peakboard LINK, no more IIS, MCP server |

## The box leaves the box

If we had to pick one article for 2026, it would be [Meet Peakboard LINK](/peakboard-hub/peakboard-link/). The application runs on the Hub server, and the screen can be anything that has a browser. What makes it remarkable is how little we have to do for it: the same pbmx file runs on a box, on BYOD or as LINK, without touching a single script.

The funny part is that we had already built a workaround. In June, we showed how to [bring a dashboard into the browser with Apache Guacamole](/administration/apache-guacamole/), with two virtual machines in Azure and a fair amount of Docker. Four months later, a menu entry in the Hub did the job. That's how it goes sometimes.

The Hub itself had a busy year, too:
* In [From v1 to v2](/peakboard-hub/hub-api/v2/), we used the new version of the Hub API to take snapshots of a running box and to move files in and out of the Hub.
* In [Stream Dream](/peakboard-hub/hub-flows/azure-event-hub/), a Hub Flow published events to Azure Event Hubs, and a Peakboard application consumed them.
* In [Folders All the Way Down](/peakboard-hub/hub-files/hierarchy-control/), we turned nested Hub folders into a browser for safety instructions.

## AI gets a job on the shop floor

In earlier years, AI on this blog often meant calling an API from a script. In 2026, it moved into the tools themselves:
* In the [Industrial Vibe Coding Tutorial](/ai/industrial-vibe-coding-tutorial/), we described a self-service terminal for a cafeteria in plain words, and Peakbot built it.
* In [Vibe Coding for the Factory Floor](/ai/vibe-coding-factory-floor/), we asked why a generic AI web app is not enough next to a machine.
* In [Open the Pod Bay Doors](/peakboard-hub/hub-api/mcp/), we connected an AI assistant to Peakboard Hub through the Model Context Protocol (MCP). It opened the doors without any argument.

## SAP, the season finale

No year without SAP! This time, it came late and all at once. From September on, six articles went deep into processes that every SAP plant knows:
* [SAP Kanban](/sap/sap-kanban/): one tap on the box, and the container switches between full and empty.
* [SAP DMS documents](/sap/sap-dms/) and the [upload into the DMS](/sap/sap-dms-upload/): drawings come out, inspection photos go in.
* [SAP CATS time entries](/sap/sap-cats/) and [how to read them back](/sap/sap-cats-read/): a terminal for working hours, in both directions.
* [The missing parts list](/sap/missing-parts-list/): CO24 has no BAPI, so we took a detour through Xtract Universal.iQ.

## Cameras, scales and a lot of registers

Our desks did not get any tidier this year. Cameras were the clear winners:
* [Camera integration](/hardware/cameras/camera-integration/) brought every camera that Windows recognizes into the Video control.
* The [Axis Q3556](/hardware/cameras/axis-q3556/) detects people and vehicles right on the device.
* The [GVision 360° camera](/hardware/cameras/gvision-360-camera/) sees the whole room, including the mess behind it.

Then there were the devices that count, weigh and measure:
* We put [CAS PDN scales](/hardware/cas-pdn/) on the dashboard.
* We continued our I/O series with the [ADAM-6051](/hardware/io-modules/adam-6051/) and the [Synergy Logic SLM-MX](/hardware/io-modules/synergy-logic-slm-mx/).
* We received a sensor over kilometers with [LoRaWAN and The Things Network](/hardware/lorawan-the-things-network/).
* We squeezed an application onto six inches with the [SCORPION 6X V2 handheld](/hardware/scorpion-6x-handheld/).

For machines that speak OPC UA, we finally got beyond simple values: we called [OPC UA methods](/opc-ua/opc-ua-methods/) and took apart [complex data types](/opc-ua/opc-ua-complex-data-types/).

## Prettier, smarter screens

Good data deserves a good screen. Seven articles were all about the UI:
* [The drawing area](/ui-design/drawing-area/) collects signatures with a finger or a pen.
* [Screenshot automation](/ui-design/screenshot-automation/) turns a chart into a PNG and sends it out.
* [Nested styled lists](/ui-design/nested-styled-lists/) put a list into a list, fed by one parameterized data flow.
* [Custom components](/ui-design/custom-components/) end the days of fixing the same tile ten times.
* [Search forms](/ui-design/search-forms/) help when the table is longer than the screen.
* [STEP files](/ui-design/step-files-worker-assistance/) bring the 3D model to the assembly line.
* [The map control](/ui-design/map-control/) took us to Chicago, to watch the trains of the Blue Line in real time.

## Microsoft 365 and friends

The office and the shop floor moved a little closer together:
* We connected [Dataverse](/microsoft-365/dataverse/dataverse-extension/) and [Business Central](/microsoft-365/business-central/).
* We turned [Microsoft Planner](/microsoft-365/graph-api/microsoft-planner/) into a Kanban board.
* We brought the [Office 365 calendar](/microsoft-365/calendars/office-365-calendar/) to the line and showed it with the [Calendar control](/microsoft-365/calendars/calendar-control/).
* And when something goes wrong at night, [SIGNL4](/data-integration/notifications/signl4/) wakes the right person.

## For the nerds

Finally, the articles for everyone who likes to look under the hood. We know who we are:
* The extension series continued with [functions](/development/extensions/functions/) and [event-triggered data sources](/development/extensions/event-triggered-data-sources/).
* [The Log Files Strike Back](/administration/log-files-debugging/) explained how to find out what an application is really doing.
* [Mind the Gap](/development/time-between-events/) calculated how long a machine was down, with a single dataflow step.
* [Look Ma, No GUI](/administration/command-line-install/) installed Peakboard from the command line.
* [Side-by-Side](/administration/byod/windows-apps/) taught BYOD to share a desktop with other apps.
* [Data Sovereignty Dismantled](/administration/data-sovereignty/) took apart a term that everybody uses and few explain.

## The blog got a makeover, too

We didn't only dismantle hardware this year, but also our own blog. Since December, every article is available in German as well, and all articles are sorted by topic instead of one long list. Old links still work.

## See you next year

As always, here's a little poem to end the year:

*No box on the wall, no cable in sight,*  
*just one little browser that glows in the night.*  
*The Kanbans are full and the hours are in,*  
*the last part was missing; it turned up in the bin.*  
*So log out, dear readers, let all the flows rest.*  
*Merry Christmas to all, and for next year, the best!*

A big thank you to everyone who read, asked, commented and found our typos. We'll be back in January, with a very small computer.

Love, Michelle

![Smiling person in a band T-shirt holding a Peakboard Box next to a Christmas tree with presents, 2026 year in review](/assets/2026-12-21/title.jpg)
