---
layout: post
title: "Draw, Sign, Approve - A New Interactive Drawing Area for Peakboard"
seo_title: "Drawing area control in Peakboard for touch signatures"
description: "The drawing area control of Peakboard 4.1 lets users draw or sign on a touchscreen. We prepare the screen and save the drawing as an image for later use."
date: 2026-01-22 00:00:00 +0000
tags: peakboardhub image
image: /assets/2026-01-22/title.jpg
image_header: /assets/2026-01-22/title.jpg
bg_alternative: true
read_more_links:
  - name: More image processing
    url: /category/image
  - name: How to build an auditing app
    url: /basics/audit-app/part-1/
downloads:
  - name: SignBoard.pbmx
    url: /assets/2026-01-22/SignBoard.pbmx
redirect_from:
  - /Draw-Sign-Approve-A-New-Interactive-Drawing-Area-for-Peakboard.html
permalink: /ui-design/drawing-area/
---
The drawing area control, introduced in [Peakboard 4.1](/administration/releases/peakboard-4-1/), lets users draw on a touchscreen with a finger or pen, most often to sign a document such as an audit result. In this article, we look at the control's settings, prepare a screen with it and process the drawing so it can be saved as an image. More controls are in our [UI design](/ui-design/) folder.

With the new version 4.1, released in late 2025, the Peakboard team introduced a new visual control: the Drawing Area. This control allows end users to draw on a touchscreen using their fingers or a pen, depending on the device. It can be used for signing documents, scribbling sketches, or similar tasks. The signature use case is likely the most common. Some readers may remember the [audit use case](/basics/audit-app/part-1/), which would be a perfect fit for using the drawing area to let users sign the final results of the audit.

## The Drawing Area Control

The control comes with several settings. End users can choose the color and thickness of the drawing line using built-in buttons. There is also a button for clearing the area and activating or deactivating the drawing process. Whether to show or hide these options to the end user can be defined through the corresponding property.

In our example, we will hide all these buttons and offer the end user only a black drawing line for their signature.

![Peakboard Designer drawing area control for order 47110815 with color, thickness and toolbar options highlighted](/assets/2026-01-22/010.png)

## Preparing the Screen

For our example, we assume the user needs to sign an order. The order number is stored in a variable. To process the signature, we must place the drawing area control into a group and name the group `SignGroup`. 

![Peakboard Designer explorer with the OrderNo variable and the SignGroup group holding the MySignatureBoard drawing area](/assets/2026-01-22/020.png)

## Processing the Drawing

To process a drawing, we use a universal function. Peakboard offers several Building Blocks to process the screenshot of a group. Our group `SignGroup` consists of only one control: the drawing area control. For uploading the signature, we use the Peakboard Hub file system to store it. However, we could also choose different destinations like SharePoint or email (see the right area of the screenshot). If necessary, we can pass the signature to an external, generic API using Base64 encoding to submit the image for processing.

In our example, the signature is stored with a timestamp and the order number in the filename in a dedicated Hub file system folder. Then, the area is cleared for the next signature.

![Peakboard Building Blocks saving a SignGroup screenshot to the OrderSignatures folder named by order and timestamp](/assets/2026-01-22/030.png)

## Result

For our test, we sign the order...

![Peakboard app for order 47110815 with a handwritten signature in the drawing area and the Confirm and Submit to Hub button](/assets/2026-01-22/040.png)

... and check the Peakboard Hub filesystem to confirm the signature is stored successfully.

![Peakboard Hub Files view with the OrderSignatures folder listing signature PNGs and a preview of the latest signature](/assets/2026-01-22/050.png)



