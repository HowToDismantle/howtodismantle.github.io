---
layout: post
title: "When Boards Meet Wheels - Part II - Navigate wheel.me robots with Peakboard"
seo_title: "Navigating wheel.me robots from a Peakboard application"
description: "We send wheel.me robots to positions from a Peakboard app with the NavigateToPositionName function and build a command stand for a wheel.me fleet."
date: 2024-07-29 00:00:00 +0200
tags: hardware
image: /assets/2024-07-29/title.png
read_more_links:
  - name: When Boards Meet Wheels - Part I - How to connect Peakboard and wheel.me robots
    url: /hardware/robots/wheel-me/
  - name: wheel.me website
    url: https://www.wheel.me/
  - name: Peakboard wheel.me Extension
    url: https://templates.peakboard.com/extensions/Wheel-Me/en
downloads:
  - name: WheelMePlayground.pbmx
    url: /assets/2024-07-29/WheelMePlayground.pbmx
redirect_from:
  - /When-Boards-Meet-Wheels-Part-II-Navigate-wheel.me-robots-with-Peaboard.html
permalink: /hardware/robots/wheel-me-navigation/
---
wheel.me robots move to a position as soon as the function `NavigateToPositionName` of the wheel.me extension is called with the robot ID and the name of the target position. In this second part of our [robots](/hardware/robots/) series, we call this function from Peakboard building blocks and build a command stand for a wheel.me fleet in production.

In the [first part](/hardware/robots/wheel-me/) of our series on how to build Peakboard applications with wheel.me, we learned how to connect to the wheel.me API and get information about floors, positions, and robots.

In this article, we will learn how to move the robots, and how to build a command stand for the wheel.me fleet inside a production environment.
Just as a reminder, we will stick to the floor and positions of the simulation environment, as shown in this map from the wheel.me portal:

![wheel.me simulation floor map used for Peakboard navigation with the robot at start point WH1 and a loop over WP01 to WP04](/assets/2024-07-29/010.png)

## Move the robot

You can send a command to move the robot by using a function that is provided by the wheel.me extension. That is, the function is a part of the robot's data source. To trigger the function with Building Blocks, we use the **Run Function** block, and select the robots list. All available functions are shown.

To command the robot to move to a certain position, there are two functions available, depending on whether we want to use the position's name or ID. In our case, we will provide the name, so we use `NavigateToPositionName`.

![Peakboard Run function building block calling NavigateToPositionName on MyRobots with the first robot ID, MyFloorID and WH1](/assets/2024-07-29/020.png)


Here's how the script works:
1. The robot's ID is taken from the first line of the robots data source.
2. The floor ID is taken from a variable, in order to make things a bit more dynamic.
3. The destination position is just the name. In our example, WH1 is the starting point. So, we use it to order the robot back to the starting point.

For all the script lovers out there, here is the same function, but in LUA:

{% highlight lua %}
data.MyRobots.NavigateToPositionName(data.MyRobots.first.ID, data.MyFloorID, 'WH1')
{% endhighlight %}

## Build an application

In this part, we'll take a look at a simple application. Let's say that the robot's mission always starts at position WH1, and we want it to go to 4 other points, WP01 to WP04, in a circle.

As the following screenshot shows, the user can enable or disable certain positions. If a position is disabled, the robot will skip it and go to the next available position. When the worker at a certain workplace is finished, we click the **Next Goal** button to command the robot to the next position.

An icon next to the position indicates where the robot is currently located. On the right side, the current metadata of the robot is shown (like the coordinates, the next position, and the current state).

![Peakboard Designer robot command screen with toggles and Next Goal buttons for WP01 to WP04, Start Mission at WH1, robot data](/assets/2024-07-29/030.png)

The robot information on the right side is directly bound to the robot's data source. It shows how the robot is moving and at the position it's currently located at.

![Peakboard robot info panel with mode Autonomous, state Navigating and location WP03, text bound to MyRobots OperatingMode](/assets/2024-07-29/040.png)

Let's see what's going on behind the **Start Mission** button. We can see in the Building Blocks that the script works like this:
1. We check if any of the workplace-related toggle buttons are active.
2. We set `NextPosition` accordingly.
3. We send a command for the robot to move to `NextPosition`, using the wheel.me API.
4. We set a separate variable to `NextPosition`.

![Peakboard Start Mission script picking NextPosition from active toggles and calling NavigateToPositionName on MyRobots](/assets/2024-07-29/050.png)

Other workplaces work similarly, but only check the remaining toggle button and workplace.

![Peakboard Next Goal script checking only Toggle3 and Toggle4, falling back to WH1 and sending the robot to NextPosition](/assets/2024-07-29/060.png)

The following screenshot shows the icon. There's an icon at every position, and we put it to `visible = true` if the icon's position is the same as the robot's position.

![Peakboard Conditional formatting rule AtWP01 making the icon visible when MyRobots CurrentPositionName equals WP01](/assets/2024-07-29/070.png)

## Result

In the following video, we can see how the app works. On the left is the Peakboard app. On the right, there's the wheel.me web portal.
1. The mission is started by clicking the button.
2. The command is sent to wheel.me API and the robot moves to the new position WP01.
3. After the robot has left the WH1 position, the icon disappears and the X/Y coordinates change constantly.
3. As soon as the robot is about to arrive at WP01, the icon also pops up at the WP01 place in the app.

![Peakboard robot command app next to the wheel.me portal, the robot leaving WH1 for WP01 with live X/Y coordinates and state](/assets/2024-07-29/result.gif)