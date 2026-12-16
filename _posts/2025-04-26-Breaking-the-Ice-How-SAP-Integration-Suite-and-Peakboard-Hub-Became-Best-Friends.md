---
layout: post
title: "SAP Integration Suite connected to the Peakboard Hub"
description: "SAP Integration Suite on SAP BTP: we build an integration flow that sends a transfer order to the Peakboard Hub API and stores it in a Hub table."
date: 2025-04-26 03:00:00 +0200
tags: peakboardhub peakboardhubapi sap
image: /assets/2025-04-26/title.png
image_landscape: /assets/2025-04-26/title_landscape.png
bg_alternative: true
read_more_links:
  - name: Peakboard Hub API Swagger portal
    url: https://api.peakboard.com/public-api/index.html
  - name: Peakboard Hub API getting started
    url: /peakboard-hub/hub-api/getting-started/
downloads:
  - name: Iflow TransferOrderToPeakboardHub.zip
    url: /assets/2025-04-26/TransferOrderToPeakboardHub.zip
redirect_from:
  - /Breaking-the-Ice-How-SAP-Integration-Suite-and-Peakboard-Hub-Became-Best-Friends.html
faq:
  - q: What is the SAP Integration Suite?
    a: "The SAP Integration Suite is SAP's integration platform as a service on SAP BTP. It connects SAP and non-SAP systems in the cloud and on-premises and bundles capabilities such as Cloud Integration for integration flows, API Management, Integration Advisor and Open Connectors."
  - q: What is an integration flow in SAP?
    a: "An integration flow, or iFlow, is a message process modeled graphically in Cloud Integration, the core capability of the SAP Integration Suite. It receives a message from a sender through an adapter, processes it in steps such as content modifiers, converters, mappings or scripts and passes it to one or more receivers, for example over HTTP, OData, SOAP or RFC."
  - q: How do we connect the SAP Integration Suite to Peakboard?
    a: "An integration flow reaches Peakboard through the Peakboard Hub API: it requests an access token with the API key, then calls an endpoint of the API over HTTP, for example to store a record in a Hub table. The other way round, an iFlow can expose an HTTP endpoint that a Peakboard application calls."
permalink: /sap/sap-integration-suite/
---

The SAP Integration Suite is the integration service of SAP BTP, where integration flows (iFlows) connect SAP and non-SAP systems through APIs. In this article, we build an iFlow that sends a transfer order to the Peakboard Hub API and stores it in a Hub table, as a blueprint for any communication from SAP to the Peakboard Hub.

The future of SAP is clear: Everything will be cloud based. The age of on-prem SAP systems is over. And when it comes to connecting systems---both SAP and non-SAP---with one another, the best solution is SAP BTP (Business Technology Platform).

A big part of SAP BTP is the SAP Integration Suite. This is where all the API magic happens, and where communication with the outside world is built and configured (more precisely, the outside-of-SAP world). One of the artifacts we can build with the SAP Integration Suite is an integration flow (iFlow). This is what we will do today.

We will build an iFlow that submits a transfer order to Peakboard Hub, and stores it in the transfer order table. That way, we can use the iFlow like a blueprint for general SAP-to-Peakboard-Hub communications.

## What is the SAP Integration Suite?

The SAP Integration Suite is the integration platform as a service (iPaaS) of SAP BTP. It runs in the cloud, connects cloud and on-premise systems from SAP and other vendors, and reaches on-premise SAP systems through the SAP Cloud Connector. Its main capabilities are:

| Capability | Purpose |
|---|---|
| Cloud Integration | Build and run integration flows that move and transform messages between systems |
| API Management | Publish, secure and monitor APIs |
| Integration Advisor | Create mapping guidelines for B2B message standards |
| Open Connectors | Prebuilt connectors to third-party cloud applications |

In this article, we use Cloud Integration. An integration flow is modeled in the browser: a sender, a chain of processing steps such as content modifiers, converters and scripts, and one or more receivers that are reached through adapters such as HTTP, OData, SOAP or RFC.

## Setup

First, we create a simple table in Peakboard Hub to store our transfer orders:

![Empty Peakboard Hub table TransferOrder with columns ID, FromLocation, ToLocation, MaterialNo, Quantity and Done](/assets/2025-04-26/010.png)

Next, we get an API key. You can learn how to do this in our [Peakboard Hub API getting started](/peakboard-hub/hub-api/getting-started/) article. We also need a valid SAP BTP account.  And finally, we create a new package and a new integration flow. 

## Build the integration flow

We will build an integration flow that does the following:
1. Add a header with our API key.
2. Call Peakboard Hub to get an access token.
3. Convert the response from the access token request into XML.
4. Use XPath to extract the access token from the XML body and store it in a property.
5. Add a header with our access token.
5. Set the request body.
6. Call the Peakboard Hub API to store the values of the transfer order into the table.

Here's what the complete integration flow looks like:

![SAP Integration Suite iFlow from HTTPS sender via auth/token, Convert To XML and Prepare Call to Peakboard Hub lists/items](/assets/2025-04-26/020.png)

### Add a header with our API key

For our first step, we add an `apiKey` header that contains our API key.  We need this header in order to get our access token in the next step.

![Content Modifier Set APIKey to Header in the SAP iFlow creating a constant apiKey message header for the Peakboard Hub API](/assets/2025-04-26/030.png)

## Call Peakboard Hub to get an access token

The next step is a request/response block that calls this external URL:

```url
https://api.peakboard.com/public-api/v1/auth/token
```

This Peakboard Hub API call returns an access token.

![HTTP receiver in the SAP iFlow with address api.peakboard.com/public-api/v1/auth/token and method GET for a Peakboard token](/assets/2025-04-26/040.png)

## Convert the response from the access token request into XML

We need to get the token from the API response. But processing JSON in an SAP integration flow is tricky. So instead, we will use XPath get the token. In order to use XPath, we first need to convert the response body into XML:

![JSON To XML Converter in the SAP iFlow with colon prefix separator and XML root element root for the Peakboard Hub reply](/assets/2025-04-26/050.png)

## Use XPath to extract the access token from the XML body and store it in a property

We apply the XPath command `//AccessToken` to the XML body in order to get the access token and store it in an internal property.

![Content Modifier Get Token from Response creating exchange property AccessToken via XPath from the Peakboard Hub reply](/assets/2025-04-26/060.png)

## Add a header with our access token

We add an `Authorization` header, in order to authenticate our API calls. We set the header to `Bearer`, combined with our access token.

![Content Modifier Prepare Call adding header Authorization with expression Bearer and property AccessToken for Peakboard Hub](/assets/2025-04-26/070.png)

## Set request body

Our request body needs to be a JSON string with the data that we want to store in the Peakboard Hub table. There are four values we need:
* `FromLocation`
* `ToLocation`
* `MaterialNo`
* `Quantity`

We get these values from the headers of the request sent to our integration flow. This means that the caller of this integration flow can submit their values by putting them into the query string of their API call.

![Prepare Call message body with JSON for Peakboard Hub list TransferOrder with FromLocation, ToLocation, MaterialNo, Quantity](/assets/2025-04-26/080.png)

## Call the Peakboard Hub API to store the values of the transfer order into the table

The final step is to call the table-store endpoint of the Peakboard Hub API:
```url
https://api.peakboard.com/public-api/v1/lists/items
```

In this case, it's a `POST` call. We set the authentication method to **None**, because we're using our header from earlier to authenticate ourselves.

![HTTP receiver in the SAP iFlow posting to the Peakboard Hub API address lists/items with method POST and authentication None](/assets/2025-04-26/090.png)

After completing all these steps, we save and deploy the service.

## Result and test

The following screenshot shows our service handling a call sent from Postman. The values to be stored are submitted as query parameters. They are mapped to the JSON during the process. As you can see, our integration service returns the response body of the Peakboard Hub API. This is done automatically, because this call is last one to be processed in the flow.

![Postman call of iFlow TransferOrderToPeakboardHub with FromLocation, ToLocation, MaterialNo and Quantity, response 200 OK](/assets/2025-04-26/100.png)

And here's what the data looks like in the Peakboard Hub table:

![Peakboard Hub table TransferOrder with a new row from X45-01-01 to DeliveryZone for material 4711 and quantity 15](/assets/2025-04-26/110.png)

## More SAP Integration Suite articles

The opposite direction, an integration flow that runs an RFC function module in an on-premise SAP system and returns the result to Peakboard as JSON, is shown in [custom SAP function modules executed with integration flows](/sap/custom-function-modules/). All SAP articles are in our [SAP](/sap/) folder.
