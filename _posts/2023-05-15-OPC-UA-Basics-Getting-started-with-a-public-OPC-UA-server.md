---
layout: post
title: "Public OPC UA server for testing with Peakboard"
description: "Public OPC UA servers and free simulators for testing, with their addresses, and a step-by-step connection to the opcuaserver.com demo server in Peakboard."
date: 2023-05-15 12:00:00 +0200
tags: opcua
image: /assets/2023-05-15/title.png
read_more_links:
  - name: OPC UA methods and how to call them from Peakboard
    url: /opc-ua/opc-ua-methods/
  - name: OPC UA complex data types
    url: /opc-ua/opc-ua-complex-data-types/
  - name: Other OPC UA topics
    url: /opc-ua/
downloads:
  - name: AirConditionMointoring.pbmx
    url: /assets/2023-05-15/AirConditionMointoring.pbmx
faq:
  - q: Is there a free public OPC UA server for testing?
    a: "Yes. Several OPC UA demo servers are open to the public without registration, for example opc.tcp://opcuaserver.com:48010 with simulated air conditioners and furnaces. They are meant for tests only: anyone can connect, and the operators can change or switch them off at any time."
  - q: How do I find OPC UA servers?
    a: "In a plant, the OPC UA server usually runs on the PLC, an edge gateway or the machine itself, and its address is in the machine documentation or the PLC project. Many networks also run a Local Discovery Server on port 4840 that lists the servers it knows. For tests, the website opcuaserver.com collects public demo servers, and a simulator such as the Prosys OPC UA Simulation Server runs locally."
  - q: What is the address of a public OPC UA test server?
    a: "One widely used public test server is opc.tcp://opcuaserver.com:48010. Other public demo servers are opc.tcp://milo.digitalpetri.com:62541/milo from the Eclipse Milo project and opc.tcp://opcuademo.sterfive.com:26543 from the node-opcua project. All of them accept anonymous connections with the security mode None."
redirect_from:
  - /OPC-UA-Basics-Getting-started-with-a-public-OPC-UA-server.html
permalink: /opc-ua/public-opc-ua-server/
---
A public OPC UA server is a demo server on the internet that anyone can connect to without hardware or registration, for example `opc.tcp://opcuaserver.com:48010`, and it is the quickest way to try OPC UA in Peakboard: a new OPC UA data source, the server URL, the endpoint None and an anonymous login are enough to read live values.

**Key takeaways**

- Public OPC UA servers such as `opc.tcp://opcuaserver.com:48010` accept anonymous connections and simulate machines with changing values.
- Free simulators such as the Prosys OPC UA Simulation Server or Microsoft OPC PLC run the same kind of test server locally, without depending on the internet.
- In Peakboard, the connection needs the server URL, an endpoint, an authentication mode and a client certificate, which the Designer creates itself.
- Public servers are for tests only, because anyone can read them and the operators can change or switch them off at any time.

## Public OPC UA servers for testing

The following demo servers accepted anonymous connections when this article was updated. The website [opcuaserver.com](http://opcuaserver.com/) keeps a list of public servers.

| Server URL | Operator or project | Content |
|---|---|---|
| `opc.tcp://opcuaserver.com:48010` | Demo server listed on opcuaserver.com | Building automation with air conditioners and furnaces, plus demo nodes of all data types |
| `opc.tcp://milo.digitalpetri.com:62541/milo` | Eclipse Milo | Demo server of the open source Java OPC UA stack |
| `opc.tcp://opcuademo.sterfive.com:26543` | node-opcua (Sterfive) | Demo server of the open source Node.js OPC UA stack |

Public servers are shared by everyone who connects to them. Values can be changed by other users, the address or the node structure can change, and a server can disappear without notice. For anything that must work tomorrow, a local simulator is the better choice.

## OPC UA server simulators

An OPC UA simulator runs a test server on the own PC or in a container. It needs no internet access, and the nodes and values can be configured to look like the real machine:

| Simulator | License | Platform | Highlights |
|---|---|---|---|
| [Prosys OPC UA Simulation Server](https://www.prosysopc.com/products/opc-ua-simulation-server/) | Free | Windows, Linux, macOS | Graphical user interface, own nodes with simulated signals such as sine, ramp or random values |
| [Microsoft OPC PLC](https://github.com/Azure-Samples/iot-edge-opc-plc) | Open source (MIT) | Docker container, Windows, Linux | Simulated PLC with configurable nodes, fast and slow changing values, alarms and methods |

Both simulators show their server URL after the start, for example `opc.tcp://localhost:53530/OPCUA/SimulationServer` for the Prosys server. In Peakboard, this URL replaces the public address in the steps below; everything else stays the same.

## Connect Peakboard to a public OPC UA server

The rest of this article connects Peakboard to `opc.tcp://opcuaserver.com:48010` and builds a small air conditioning dashboard. The finished PBMX file is available for download at the end of the article.

### Create the OPC UA data source

In the Peakboard Designer, we add a new OPC UA data source.

![Peakboard Designer explorer with the Add data source menu open and the OPC UA data source marked in the list of sources](/assets/2023-05-15/010.png)

We enter a name and the server URL `opc.tcp://opcuaserver.com:48010` and click the refresh button next to the endpoint to load the endpoints of the server. There are several endpoints because the server offers different security levels: with or without authentication, and with different levels of encryption. For a first test, we use the simplest one, the security mode `None`, and leave the authentication on `Anonymous`.

![Peakboard OPC UA connection with the opcuaserver.com server URL, the endpoint None and anonymous authentication](/assets/2023-05-15/020.png)

### Create a client certificate

Every OPC UA client identifies itself with a certificate. If there is none yet, the Designer creates one: we click **Load client certificate**, then **Create**, fill in the basic information such as the common name and click **Create** again.

![Peakboard dialog for a new OPC UA client certificate with common name, organization, validity and key strength](/assets/2023-05-15/030.png)

### Browse the nodes and subscribe

The **Connect** button checks the connection. Then we click **Manage subscriptions**. If everything works, the hierarchy of nodes appears. Every OPC UA server organizes its data points as such a hierarchy, and this demo server offers all kinds of demo data with different data types to experiment with.

Under `BuildingAutomation`, there are several `AirConditioner_X` nodes. Each of them represents an air conditioner with a few variables: `State` says whether it is on or off, `Temperature` is the current temperature, and `TemperatureSetPoint` is the target temperature. The last variable we need is `PowerConsumption`: if it is greater than zero, the air conditioner is actually cooling. We select these four nodes and return to the main dialog.

![Peakboard node browser of the public OPC UA server with state, temperature, setpoint and power of AirConditioner_1](/assets/2023-05-15/040.png)

### Watch the live values

Now we can get real values from the server. A click on **Enable listener** starts the data flow. The current temperature updates every few seconds, and as soon as it rises above the setpoint, the power consumption goes up, because the air conditioner starts cooling again.

![Peakboard preview with live values of the simulated air conditioner arriving from the public OPC UA server every few seconds](/assets/2023-05-15/050.gif)

## Build the dashboard

With the data in place, the dashboard uses a few tiles to show actual and target temperature. It also contains a second air conditioner, with the same pattern and different nodes, and a snowflake icon that changes its color with conditional formatting, without any script. Our article on [conditional formatting with icons]({% post_url 2023-05-08-Use-Conditional-Formatting-with-icons-for-machine-states-no-script-no-code %}) explains how this works. Every time the power consumption goes up, the snowflake turns bright.

![Peakboard Designer with two OPC UA data sources and the air condition monitoring screen with tiles and snowflake icons](/assets/2023-05-15/060.png)

And this is how the dashboard looks at runtime.

![Peakboard air condition monitoring dashboard at runtime with actual and set temperature of two air conditioners from OPC UA](/assets/2023-05-15/title.png)

## More OPC UA articles

The same demo server also offers methods to switch the air conditioners on and off, which our article on [OPC UA methods](/opc-ua/opc-ua-methods/) uses, and structured nodes with arrays and nested objects are covered in [OPC UA complex data types](/opc-ua/opc-ua-complex-data-types/). What OPC UA is and which articles cover it is collected on our [OPC UA](/opc-ua/) page, and the OPC UA data source itself is described on the [Peakboard OPC UA page](https://www.peakboard.com/en/data-connection/opc-ua).
