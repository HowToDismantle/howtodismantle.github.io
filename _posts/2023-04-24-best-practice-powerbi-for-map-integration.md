---
layout: post
title: "Best Practice - Use Power BI for integrating maps"
description: "Maps in a Peakboard dashboard via Power BI: we build a report with a bubble map, pin it to a Power BI dashboard and embed that map in a Peakboard application."
date: 2023-04-24 12:00:00 +0200
tags: tutorial bestpractice office365
image: /assets/2023-04-24/title.png
read_more_links:
  - name: Microsoft Power BI Playground for Newbies
    url: https://playground.powerbi.com/en-us/
  - name: Microsoft Documentation  - Embed a report
    url: https://learn.microsoft.com/en-us/javascript/api/overview/powerbi/embed-report
downloads:
  - name: PowerBIMapIntegration.pbmx
    url: /assets/2023-04-24/PowerBIMapIntegration.pbmx
redirect_from:
  - /best-practice-powerbi-for-map-integration.html
permalink: /microsoft-365/power-bi/maps/
---
A Peakboard application can show a map by embedding a Power BI dashboard tile, so map visuals from Power BI sit next to live data from other sources on the same screen. In this article, we build a Power BI report with a bubble map of Asia's ten largest economies, pin the map to a dashboard and put it on a Peakboard canvas. More articles are in our [Power BI](/microsoft-365/power-bi/) folder.

A lot of people use Peakboard as a medium to integrate Power BI dashboards with other data, and create a dashboard that mashes up both non-Power-BI with Power-BI visuals and data. In today's article, we will see how to do just that. We will build a Power BI report with certain elements, including a map which we will put onto a Peakboard canvas.

## Building the Power BI report

Our sample report contains a table of Asia's 10 largest economies, along with their GPD. Beside the table is a map representing the data. Each bubble represents one country. Feel free to download the PBIX [here](/assets/2023-04-24/GDPPerCountry.pbix).

![Power BI Desktop report with a GDP table of ten Asian countries and a bubble map, later embedded in Peakboard](/assets/2023-04-24/010.png)

Go ahead and upload this report to a Power BI workspace. Along with that, create a new, empty dashboard there.

![Power BI workspace DismantleWorkspace listing the DismantleDashboard dashboard and GDPPerCountry report for Peakboard](/assets/2023-04-24/020.png)

Open the report from the workspace overview and click on the pin in the top-right corner of the map visual. Then, pin it to the dashboard. That's it! We only need the visual to be pinned somewhere on a dashboard in order to pick it out later in Peakboard. In this case, it's called a _Tile_ in the language of Power BI.

![Power BI Pin to dashboard dialog pinning the map visual to the existing DismantleDashboard for use in Peakboard](/assets/2023-04-24/025.png)

## Requirements for embedding Power BI artifacts

In order to embed Power BI reports and tiles in external apps, you first need a registered App in your Azure AD. To learn how to do this, please check the [Peakboard documentation](https://help.peakboard.com/controls/Extended/en-power-bi.html). Each step is explained there, especially how to get the client ID and the tenant ID which we will need later.

Besides this, you will need to provide user credentials for a user that has access to the workspace we created earlier.
You need a real user beside the app registration. It's doesn't make much sense, but that's just how Microsoft designed it, so please complain to them. Another unfortunate thing is that this process doesn't support 2FA. So in case you have a 2FA policy in place, please deactivate it for this specific user and restrict their permissions as much as possible, to maintain an acceptable level of security.

## Building the board

Let's begin on the Peakboard side by dragging a new Power BI control onto the canvas. The control asks you for the IDs you collected during the setup process of the app registration. It also asks you for a user with enough permissions to access the workspace. After entering all the information, log in.

![Peakboard Power BI control Authentication tab with client ID, tenant ID, username and password fields and Log in button](/assets/2023-04-24/030.png)

On the next pane, you can select the name of the shared workspace. If the user who created the workspace is the same as the user here, it might be a _private_ workspace instead of a _shared_ workspace.

Peakboard lets you embed two types of objects: reports or dashboard tiles. In the real world, most people prefer to embed a single dashboard's tile rather than a whole report, because it's cleaner and simpler. But the decision depends on the use case. We're sticking to our sample dashboard, as shown in the screenshot.

![Peakboard Power BI control settings with shared workspace, Dashboard Tile option, DismantleDashboard and tile Sum of GDP](/assets/2023-04-24/040.png)

And now we're all set to enjoy our dashboard tile as part of the Peakboard canvas.

![Peakboard Designer canvas titled Asian Country's GDP showing the embedded Power BI bubble map tile of Asian economies](/assets/2023-04-24/050.png)

## Troubleshooting and tips

- Be very careful with the API permissions during app registration. The permissions are listed in the help file, but they may vary for some use cases. It may be necessary to add additional permissions.
- Be very careful with the username and password, especially when switching off 2FA. Restrict the user's permissions as much as possible.
- In most cases, dashboard tiles are better than a whole report. When in doubt, use the tiles.

