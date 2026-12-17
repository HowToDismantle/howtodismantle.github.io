---
layout: post
title: "OPC UA methods and how to call them from Peakboard"
description: "OPC UA methods are functions on an OPC UA server. We explain object nodes, method nodes and node IDs, and call methods from Peakboard with building blocks."
date: 2026-04-04 00:00:00 +0000
tags: opcua
image: /assets/2026-04-04/title.png
image_header: /assets/2026-04-04/title.png
bg_alternative: true
read_more_links:
  - name: More OPC UA
    url: /opc-ua/
downloads:
  - name: OPCUAMethods.pbmx
    url: /assets/2026-04-04/OPCUAMethods.pbmx
redirect_from:
  - /OPC-UA-Basics-Calling-functions-in-OPC-UA-and-switch-the-AC-off.html
  - /Advanced-OPC-UA-Function-Calls-in-Peakboard.html
permalink: /opc-ua/opc-ua-methods/
---
An OPC UA method is a function that an [OPC UA](/opc-ua/) server offers on one of its objects, such as starting a machine or filling a tank, and a client calls it with the node ID of the object, the node ID of the method and any input arguments. Since version 4.2, Peakboard calls OPC UA methods with the building blocks Call method and Call method with return value, without a single line of Lua.

Feel free to download the accompanying [pbmx](/assets/2026-04-04/OPCUAMethods.pbmx) file, which is fully functional and relies on a public OPC UA server. Caffeine not included.


## What is an OPC UA method?

In the address space of an OPC UA server, everything is a node. Variable nodes hold values such as a temperature, object nodes group the nodes that belong together, for example everything about one air conditioner, and method nodes are functions attached to an object. OPC UA browsers such as [UaExpert](https://www.unified-automation.com/products/development-tools/uaexpert.html) show methods with a pink box icon.

To call a method, a client needs two node IDs: the ID of the object the method belongs to and the ID of the method itself. A node ID combines a namespace index with an identifier. On the demo server `opc.tcp://opcuaserver.com:48010` from our [public OPC UA server article](/opc-ua/public-opc-ua-server/), the air conditioner object is `ns=3;s=AirConditioner_1`, and its start method is `ns=3;s=AirConditioner_1.Start`. Like functions in a programming language, methods can take input arguments and return output arguments.

![UaExpert Attributes pane showing NodeId ns=3;s=AirConditioner_1 of an object node, the ID Peakboard needs for method calls](/assets/2023-06-01/030.png)

Up to Peakboard 4.2, a method call needed a line of Lua with exactly these two node IDs. Today, the building blocks browse the methods of a data source directly, as the following example shows.

## The requirements

In our example, we use the publicly available OPC UA server `opc.tcp://opcuademo.sterfive.com:26543`. It offers many exciting nodes and applications we can play with. We opt for the `DeviceSet/CoffeeMaschineB`, which simulates a fully functional coffee machine — sadly, still only virtual. In the `Parameters` directory, we can find some interesting attributes to display later in our coffee machine mini UI. 

![Peakboard Edit OPC UA data dialog with Select OPC UA nodes tree subscribing to CoffeeMachineB parameters like WaterTankLevel](/assets/2026-04-04/opcua-coffee-parameters.png)

In a simple UI, we just display the water tank and milk tank levels, along with two text fields for status information. Minimalism meets caffeine, and our coffee machine dashboard is ready for action.

![Peakboard Designer canvas with Make Americano and Fill Tank buttons and Watertank tile bound to Sterfive WaterTankLevel](/assets/2026-04-04/opcua-coffee-ui-example.png)


## The OPC UA functions

Let’s take a look at the Building Blocks behind the `Fill Tank` function. With the corresponding Building Block, we use the value help to browse all available functions of a data source. We can choose `Fill Tank`. That’s it! Now the function is executed when the button is pressed. No more secret handshakes required.

![Peakboard Building Block Call method for the Sterfive connection, with FillTank picked from MethodSet in the OPC UA node tree](/assets/2026-04-04/opcua-fill-tank-function.png)

Now, let’s examine the coffee-making process. The corresponding function is `MakeCoffee`. It receives a parameter to identify the recipe to use for the process. In our example, we just go for black coffee — "Americano". We even get feedback from the machine. The answer is a JSON string, because apparently, even coffee machines speak JSON these days.

![Peakboard Building Block calling the OPC UA method MakeCoffee on CoffeeMachineB with the RecipeName parameter Americano](/assets/2026-04-04/opcua-makecoffee-function.png)

The returned JSON consists of an array. While the first element is just a boolean variable to indicate the success of starting the coffee-making process, the second element contains a detailed error message, in case the process can’t be executed. For a successful start, it would be `[true,[]]`, and as an example for a problem, it could be `[false,["not enough water"]]`. 

![Peakboard block Call method with return value storing the MakeCoffee result for RecipeName Americano in variable returnjson](/assets/2026-04-04/opcua-json-return-example.png)

In the following steps, we need to take care of the complex return value. We simply use the JPath Building Block to separate and extract the two information elements. The JPath expression for the first element would be `$[0]`, and for the error message, it’s `$[1][0]`. The following screenshot shows how to process the return value accordingly. 

![Peakboard Building Blocks using JSON paths on the MakeCoffee return to read the success flag and error message into a text](/assets/2026-04-04/opcua-jpath-extraction.png)


## Result

The video shows our coffee machine UI in action. With the first click, we get a positive response. But when we click a second time while the first process hasn’t finished yet, it refuses to start a new one. Even virtual coffee machines need a break!

![Animated Peakboard coffee machine dashboard with Make Americano and Fill Tank buttons and live Watertank and Milk levels](/assets/2026-04-04/opcua-coffee-ui-demo.gif)

