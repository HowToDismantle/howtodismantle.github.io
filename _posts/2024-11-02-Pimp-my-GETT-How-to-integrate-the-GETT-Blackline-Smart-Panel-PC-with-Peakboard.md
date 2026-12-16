---
layout: post
title: "Pimp my GETT - How to integrate the GETT BlackLine Smart Panel PC with Peakboard"
seo_title: "GETT BlackLine Smart Panel PC buttons in Peakboard"
description: "The GETT BlackLine Smart Panel PC runs Peakboard BYOD and has six function keys and an RFID reader. We use the buttons to switch screens in a Peakboard app."
date: 2024-11-02 12:00:00 +0200
tags: hardware
image: /assets/2024-11-02/title.jpg
read_more_links:
  - name: Peakboard Hardware Guide
    url: /hardwareguide
  - name: GETT website
    url: https://gett-group.com/panel-pc
downloads:
  - name: GettBlackLineShowcase.pbmx
    url: /assets/2024-11-02/GettBlackLineShowcase.pbmx
redirect_from:
  - /Pimp-my-GETT-How-to-integrate-the-GETT-Blackline-Smart-Panel-PC-with-Peakboard.html
permalink: /hardware/gett-blackline-panel-pc/
---
The GETT BlackLine Smart Panel PC is a rugged panel PC for food production and harsh environments that runs the Peakboard BYOD runtime and comes with six function buttons and an RFID reader. Because the buttons send the keys F1 to F6, a Peakboard application catches them with the global Key pressed event, and in this article we use them to switch between screens.

Since the official release of Peakboard BYOD in 2023, more and more Peakboard users have installed the BYOD runtime on their own devices. This is especially popular in environments with special requirements for screens---for example, in food production or in extreme heat or dirt.

Some of the screens commonly seen in these environments are the BlackLine Panel PCs by German manufacturer [GETT](https://gett-group.com/panel-pc). These come with an RFID reader and 6 special-purpose buttons.

In this article, you'll learn how to let Peakboard applications interact with these buttons. If you're a proud owner of a BlackLine PC, feel free to download [the showcase](/assets/2024-11-02/GettBlackLineShowcase.pbmx) and try it out on your own.

![Finger pressing a green lit function button on a GETT BlackLine Smart Panel PC next to an emergency stop, used with Peakboard](/assets/2024-11-02/010.jpeg)

## Get the button press event

GETT designed their buttons to simulate a normal keyboard press. This makes it super easy to catch the event within the Peakboard application by using the global "Key pressed" event.

![Peakboard Designer Global events context menu with Key pressed highlighted among swipe, screen clicked and error events](/assets/2024-11-02/020.png)

Within the "Key pressed" event, we check if the pressed key is one of the function keys (`F1` to `F6`), and then show the corresponding screen. That's all!

![Peakboard Building Blocks in the Key pressed event mapping the function keys F1 to F6 to screens B, I, J, O, P and Q](/assets/2024-11-02/030.png)

## Make the keys light up

The GETT BlackLine offers more than a simple button press. The buttons also have LED lighting.

For Peakboard to be able to use the button lights, we need the "Gett HMI Keys" extension. It can be installed like any other extension, in the **Extensions** section of the data sources.

![Peakboard Add data source dialog in the Extensions section with the Gett HMI Keys extension selected next to Databricks](/assets/2024-11-02/040.png)

To control the lights, we need exactly one instance of the data source in the project. So we add the data source and refresh the data.

You can see this as a fake data source without any real data. The only reason we need it is to give us access to the built-in functions, in Building Blocks.

![Peakboard custom list data source GETT_Extension of GettKeyConfigExtensionList with a refreshed preview showing Dummy True](/assets/2024-11-02/050.png)

Let's say we want to give the buttons a white light. And we want the button to turn orange when the corresponding screen is activated. The following screenshot shows how we do this.

We use the `SetMultipleKeyColor` function. We set the five inactive buttons to white (color code `#FFFFFF`). And we set the active one to orange (color code `#FFA500`).

Also, here's a website for [converting hex codes and RGB values](https://www.rapidtables.com/convert/color/hex-to-rgb.html).

![Peakboard Building Block calling SetMultipleKeysColor on GETT_Extension with key 3 set to FFA500 and the other keys FFFFFF](/assets/2024-11-02/060.png)

In our script, we don't change the colors at the exact same time that we change the screen. We use the activation event of a screen to start a timer of 300ms. Once that timer expires, we change the colors.

The reason for this is that it always takes some factions of a second before the screen loads. The added delay makes the screen show up at the exact same time that the buttons change color.

![Peakboard Building Block Start timer with TimerB, used in the screen activation event to delay the GETT button colour change](/assets/2024-11-02/070.png)

## One more thing

Setting the colors of the buttons as explained above is by far the most common use case of the GETT extension. However, it also allows you to do some others things:

- Activate/deactivate the blink mode (makes the button blink).
- Activate/deactivate the switch mode (use the button to swap between states).
- Force the user to use a long press to activate the button.

Whether the feature makes sense is usually determined by the use case. Most customers use customized buttons, not just `F1` to `F6` like in our example.

![Peakboard Building Block for GETT_Extension with the function dropdown listing SetKeyColor, blink, switch and delay options](/assets/2024-11-02/080.png)

## Result

The following short video shows the script from above in action when running on a GETT BlackLine PC.

{% include youtube.html id="y2L8xzesbls" %}
