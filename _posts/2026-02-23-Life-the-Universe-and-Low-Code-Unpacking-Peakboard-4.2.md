---
layout: post
title: "Life, the Universe, and Low-Code - Unpacking Peakboard 4.2"
seo_title: "Peakboard 4.2: data flows, nested lists and cameras"
description: "Peakboard 4.2 brings parameterized data flows, nested styled lists, camera integration, OPC UA functions and complex nodes, and better performance."
date: 2026-02-23 01:00:00 +0200
tags: administration
image: /assets/2026-02-23/title.png
image_header: /assets/2026-02-23/title.png
bg_alternative: true
read_more_links:
  - name: Official Version History
    url: https://help.peakboard.com/misc/en-version-history.html
  - name: Infinite Precision - Engineering High-End UI with Parameterized Data Flows and Nested Styled Lists
    url: /ui-design/nested-styled-lists/
redirect_from:
  - /Life-the-Universe-and-Low-Code-Unpacking-Peakboard-4.2.html
permalink: /administration/releases/peakboard-4-2/
---
Peakboard 4.2 brings five main features: parameterized data flows, nested styled lists, [camera integration](/hardware/cameras/camera-integration/) with the Video control, performance improvements, and [OPC UA](/opc-ua/) functions and complex nodes. In this article, we explore how each of these works. More releases are in our [releases](/administration/releases/) folder.

The long-awaited [Peakboard version 4.2](https://help.peakboard.com/misc/en-version-history.html) is finally here!

Let's take a look at the most important features:

1. Parameterized data flows
1. Nested styled lists
1. Camera integration
1. Performance improvements
1. OPC UA Functions and complex nodes

Let's explore how these features work!

## Parameterized Data Flows

Since their introduction more than three years ago, data flows have been the number one tool for transforming data from its original shape to the form needed for visualization or processing. With the new version, we can use parameterized data flows. The idea is to always use the same data flow for different tasks, as long as the data flows are similar and distinguished by one or more parameters. [In this article](/ui-design/nested-styled-lists/), we were discussing a great example of how to filter the same source for different parameters using only one dedicated data flow.

![Peakboard data flow ProductsForOneBrand with Parameters button and Edit parameters dialog defining Brand as String, Apple](/assets/2026-02-23/010.png)

## Nested Styled Lists

Many dedicated Peakboard users have asked for a better option to build UIs that display multidimensional data. With version 4.2, nested styled lists are now a reality. We can place a styled list within the template of another styled list to create Kanban-board-like applications that are fully dynamic. This means that the data for both dimensions does not need to be known during design time. This works perfectly in combination with [parameterized data flows](/ui-design/nested-styled-lists/).

![Peakboard nested styled lists on a product selection screen with brand columns like Apple and Oppo, each listing its products](/assets/2026-02-23/020.png)

## Camera Integration

Peakboard is more commonly used on regular tablets rather than fixed touch screens. Along with this type of usage, we can now access the camera from within the Peakboard application. There are many use cases available, such as documenting quality problems. Even more sophisticated use cases, like using image recognition along with AI, are possible. For the first steps on how to access, handle, and process camera images, we will discuss this in [The Eyes-On Interface - A Deep Dive into Peakboard Camera Integration](/hardware/cameras/camera-integration/).

## Performance Improvements

Good performance and excellent responsiveness are among the most important attributes for happy end users. In version 4.2, there are numerous performance improvements for both designer users and end users. This is especially true for large applications with many different data sources and/or a high refresh frequency. The most important improvement is the prevention of refresh queuing. This means that a refresh is automatically canceled when the data source is already refreshing and has another refresh in the queue. So, the runtime automatically prevents refreshes from accumulating and unnecessarily slowing down the application. 

## OPC UA Functions and complex nodes

The OPC UA universe is dealing with more and more complex nodes that can carry lots of dynamic information. The new version introduces an improved node handling to allow complex and nested nodes. Beside this it offers new Building Blocks for calling OPC UA functions. So no native LUA coding is necessary anymore. Both advanced techniques are summarized in the articles [Advanced OPC UA - Function Calls in Peakboard](/opc-ua/opc-ua-methods/) and [Advanced OPC UA - Orchestrating and Processing Complex Nodes](/opc-ua/opc-ua-complex-data-types/).