---
layout: post
title: "OPC UA client tools for Windows compared"
description: "OPC UA clients for Windows compared: free tools such as UaExpert, Prosys OPC UA Browser and open source clients, and how the Peakboard Designer browses nodes."
date: 2023-03-01 00:00:00 +0000
tags: opcua
read_more_links:
  - name: Public OPC UA server for testing
    url: /opc-ua/public-opc-ua-server/
  - name: OPC UA methods and how to call them from Peakboard
    url: /opc-ua/opc-ua-methods/
  - name: Other OPC UA topics
    url: /opc-ua/
faq:
  - q: What is an OPC UA client?
    a: "An OPC UA client is a program that connects to an OPC UA server, browses its address space, reads and writes node values, subscribes to changes and calls methods. Test tools such as UaExpert are clients, and so are SCADA systems, MES software and dashboards such as Peakboard."
  - q: How is an OPC UA client set up?
    a: "The client needs the server URL, for example opc.tcp://opcuaserver.com:48010. It then loads the endpoints of the server, one endpoint with a security mode and policy is selected, and the login is set to anonymous, user name and password or a certificate. Most clients create their own client certificate, which the server may have to trust before the connection works."
  - q: Is OPC UA open source?
    a: "OPC UA is an open standard of the OPC Foundation, and the specification is available to everyone. There are several open source implementations, for example the UA .NET Standard stack of the OPC Foundation, open62541 for C, Eclipse Milo for Java and node-opcua for Node.js, and some free clients such as opcua-client-gui and opcua-commander are built on them."
permalink: /opc-ua/opc-ua-client/
---
An OPC UA client is a program that connects to an OPC UA server to browse its nodes, read and write values, subscribe to changes and call methods, and for Windows there are several free clients for testing, such as UaExpert, the Prosys OPC UA Browser and open source tools, while the Peakboard Designer has its own node browser and live preview built in.

**Key takeaways**

- A test client is the quickest way to check whether an OPC UA server is reachable and which nodes it offers.
- UaExpert and the Prosys OPC UA Browser are free graphical clients for Windows, and open source clients such as opcua-client-gui and opcua-commander exist as well.
- Every client needs the same information: the server URL, an endpoint with a security mode, a login and a client certificate.
- The Peakboard Designer browses nodes and shows live values directly in the OPC UA data source, but a data source with a working connection has to be created first.

## What is an OPC UA client?

OPC UA follows a client and server model. The server runs on the PLC, an edge gateway or the machine and offers its data as a hierarchy of nodes, its address space. The client connects to the server and uses it: it **browses** the address space, **reads** and **writes** node values, **subscribes** to nodes so that the server reports every change, and **calls methods**, the functions a server offers.

Test clients exist to look into a server without building an application first: which nodes are there, which data types do they have, how often do the values change, does the login work. Once that is clear, the production client, for example a SCADA system or a Peakboard dashboard, connects to the same nodes.

## OPC UA clients for Windows compared

| Client | License | Platform | Highlights |
|---|---|---|---|
| UaExpert (Unified Automation) | Free, download after registration | Windows, Linux | The most widely used test client, with address space browser, data access view, method calls, event view and plugins such as a performance test |
| Prosys OPC UA Browser | Free | Windows, Linux, macOS | Graphical client from the maker of the Prosys simulation server, with browsing, reading, writing, subscriptions and method calls |
| UA .NET Standard reference client (OPC Foundation) | Open source | Windows (.NET) | Sample client of the official OPC Foundation stack, mainly for developers who build on that stack |
| opcua-client-gui (FreeOpcUa) | Open source | Windows, Linux, macOS (Python) | Small graphical client for browsing, subscriptions and method calls |
| opcua-commander (node-opcua) | Open source | Windows, Linux, macOS (Node.js) | Client for the console, useful on servers and gateways without a desktop |
| Peakboard Designer | Part of Peakboard | Windows | Node browser and live preview inside the OPC UA data source, directly connected to the dashboard |

For a first look at an unknown server, UaExpert or the Prosys OPC UA Browser are the usual choice. On a machine without a desktop, such as a Linux gateway, opcua-commander does the job in a terminal.

## Setting up an OPC UA client

The steps are the same in every client:

1. **Server URL:** the address of the server, such as `opc.tcp://opcuaserver.com:48010`. Port 4840 is the default port for OPC UA over TCP, but many servers use their own.
2. **Endpoint:** the client loads the endpoints of the server. Each endpoint combines a security mode (`None`, `Sign` or `SignAndEncrypt`) with a security policy such as `Basic256Sha256`.
3. **Login:** anonymous, user name and password, or a user certificate, depending on what the server allows.
4. **Client certificate:** every client identifies itself with an application certificate. Most clients create one on the first start. With a secure endpoint, the server often rejects the first connection until an administrator moves the client certificate to the trusted list.

For first tests, a [public OPC UA server](/opc-ua/public-opc-ua-server/) with the security mode `None` and an anonymous login avoids all certificate questions.

## The Peakboard Designer as an OPC UA client

Peakboard is an OPC UA client as well, and the OPC UA data source in the Designer offers the same functions a test client needs. After the connection is set up, **Manage subscriptions** opens a node browser. Selecting a node shows its attributes, such as the node ID, node class and data type, and the checked nodes become columns of the data source.

![Peakboard node browser of an OPC UA data source with the address space of the server, selected nodes and the attributes pane](/assets/2023-05-15/040.png)

Back in the data source dialog, **Enable listener** in the preview shows the incoming values live, so it is easy to see how often a node changes, without placing a single control on the screen.

![Peakboard preview of an OPC UA data source with the listener on, showing live values of the subscribed nodes as they change](/assets/2023-05-15/050.gif)

The limitation is that the browser lives inside a data source: before the first node is visible, a data source with a working connection has to exist. For a quick look at a completely unknown server, a standalone client such as UaExpert is faster. Once the nodes are known, the Designer has the advantage that the selected nodes are already in the application, and methods can be called with the building blocks shown in our article on [OPC UA methods](/opc-ua/opc-ua-methods/).

## More OPC UA articles

Public servers and free simulators to test any of these clients against are listed in [Public OPC UA server for testing](/opc-ua/public-opc-ua-server/). What OPC UA is and which articles cover it is collected on our [OPC UA](/opc-ua/) page, and the OPC UA data source itself is described on the [Peakboard OPC UA page](https://www.peakboard.com/en/data-connection/opc-ua).
