---
layout: post
title: "Hub Flows IV - Peakboard Flows in Production - Asynchronous SAP Confirmation Processing"
seo_title: "Asynchronous SAP confirmations with Peakboard Hub Flows"
description: "A Hub list as a message queue: Peakboard apps store SAP confirmations in the list, and a Hub Flow sends them to SAP asynchronously, so no confirmation is lost."
date: 2025-09-24 00:00:00 +0000
tags: hubflows sap
image: /assets/2025-09-24/title.png
image_header: /assets/2025-09-24/title_landscape.png
bg_alternative: true
read_more_links:
  - name: All articles about Hub Flows
    url: /peakboard-hub/hub-flows/
downloads:
  - name: SAPProdOrderConfQueueing.pbfx
    url: /assets/2025-09-24/SAPProdOrderConfQueueing.pbfx
redirect_from:
  - /Hub-Flows-IV-Peakboard-Flows-in-Production-Asynchronous-SAP-Confirmation-Processing.html
permalink: /peakboard-hub/hub-flows/sap-confirmation-processing/
---
A Hub list can serve as a message queue: the Peakboard application stores each order confirmation in the list, and a Hub Flow sends the entries to [SAP](/sap/) one by one in the background, so the worker never waits for SAP and no confirmation is lost when SAP is unavailable. In this fourth part of our [Hub Flows](/peakboard-hub/hub-flows/) series, we build the queue, the flow and the deployment.

In this part of our [Hub Flows series](/peakboard-hub/hub-flows/), we'll look at another common design pattern: A message queue that sends messages asynchronously. Before continuing, make sure you understand the [basics of Hub Flows](/peakboard-hub/hub-flows/historize-mqtt-messages/).

## What is a message queue?

A [message queue](https://www.ibm.com/think/topics/message-queues) accepts messages from producers. It temporarily stores the messages, before sending them to the target of the message.

Here's an example of how you could use a message queue with Peakboard:
1. A user uses a Peakboard app to confirm an order.
1. The Peakboard app sends an order confirmation to a Hub list, which acts as the message queue.
1. A Hub Flow loops over the order confirmations in the Hub list, and processes each one, sending them to the company's ERP system.

Of course, you could do the exact same thing without a message queue, and in fewer steps:
1. A user uses a Peakboard app to confirm an order.
1. The Peakboard app sends an order confirmation to the company's ERP system.

So why would you want to use a message queue at all?

### Avoid blocking

The biggest reason to use a message queue is to avoid blocking the Peakboard app. If the app sends an order confirmation directly (synchronously) to the ERP system, then the app has to wait for the ERP system to process the order and respond to the app. While the Peaboard app is waiting for the ERP system, it cannot do anything else. It is *blocked*.

On the other hand, if the Peakboard app sends the order confirmation to a message queue, then it only needs to wait for the message queue to store the confirmation (and for a Hub list, this is very quick). As soon as the message queue finishes storing the message, the Peakboard app can get back to work.

### Handle failures automatically

Another reason to use a message queue is so that the Hub Flow can handle any problems with the message not being accepted. For example, if the target (like an ERP system) is unreachable, or if the message can't be processed for other reasons (e.g. the order is blocked)---then we want to send the message again, after a while.

Normally, our Peakboard app would have to handle these unexpected events and error cases itself. But with a message queue, the Peakboard app doesn't need to worry about it at all. As soon as the app sends the message to the queue, it's no longer the app's responsibility. It's the Hub Flow's job to send the message to the ERP system, handle any failures, and re-send the message, if needed.


## An example

Now, let's build an example. Assume that there is a Peakboard app that sends order confirmation messages to an SAP system directly.

Our job is to do the following:
1. Create a Hub list (message queue), where the app can send the confirmations instead.
1. Create a Hub Flow that loops over all unprocessed messages in the Hub list, and send them to SAP.

For more details about how to send an order confirmation to SAP, take a look at our [SAP order confirmation article](/sap/production-order-confirmation/). We'll use the same techniques that are discussed in that article. But the focus of this article is on the Hub Flow.

## Create the message queue

We create a new [Hub list](https://help.peakboard.com/hub/Lists/en-hub_new-list.html) to act as our message queue. Our messages are SAP order confirmations. So, we add the following columns to the Hub list:

| Column | Description |
| ------ | ----------- |
| `ConfirmationNo`| Confirmation number that identifies the production order.
| `YieldQuantity` | Quantity of usable pieces in the confirmation.
| `ScrapQuantity` | Quantity of unusable scrap pieces in the confirmation.
| `MachineTime`   | The amount of machine time used used to produce the goods.
| `State`         | State of the confirmation: `N` (new), `D` (done), or `E` (error).
| `Message`       | Response message from SAP, if the confirmation was sent.

Note that the last two columns (`State` and `Message`) have nothing to do with the order confirmation itself. Instead, they are used by our Hub Flow to keep track of which messages have been processed, and to give status info to a user.

The following screenshot shows an example of what this list might look like. There are two confirmations in the list: One was processed by the Flow successfully (`State = D`), and the other ran into an error (`State = E`).

![Peakboard Hub list SAPConfirmations with two rows, one saved with State D and one failed with State E and an SAP message](/assets/2025-09-24/peakboard-hub-list-confirmations-status.png)

## Build the Hub Flow

Now, let's build the Hub Flow. We create a new Hub Flow project.

### Add the Hub list data source
Next, we add a data source for our Hub List. We use the filter `State ~= D`. This means that the data source includes all rows in the Hub List that don't have a `State` of `D`.

In other words, the data source includes all rows with a `State` of `N` (new confirmations that the Flow has not touched) or `E` (confirmations that the Flow tried to process but resulted in an error). This way, the data source only includes order confirmations that we still need to process.

![Peakboard Hub list data source OpenConfirmations on SAPConfirmations with advanced filter State ~= D and a two row preview](/assets/2025-09-24/peakboard-hub-flow-data-source-filter.png)


### Create variables
We create four new variables, which we will use in our SAP XQL statement:
* `ConfirmationNo`
* `YieldQuantity`
* `ScrapQuantity`
* `MachineTime`

![Peakboard Hub Flow variables ConfirmationNo, MachineTime, ScrapQuantity and YieldQuantity with the Edit variable dialog open](/assets/2025-09-24/peakboard-hub-flow-confirmation-variables.png)

### Create the SAP data source
Now, we create our SAP data source. We use this data source to send the order confirmations to SAP.

We add the following XQL statement to the data source. It has placeholders for the variables that we created.
We also store the `DETAIL_RETURN` table. This table contains the response status and message from SAP, which we will need later.

{% highlight sql %}
EXECUTE FUNCTION 'BAPI_PRODORDCONF_CREATE_TT'
   TABLES
      TIMETICKETS = ((CONF_NO, YIELD, SCRAP, CONF_ACTIVITY2, CONF_ACTI_UNIT2, CONF_TEXT),
         ('#[ConfirmationNo]#', '#[YieldQuantity]#', '#[ScrapQuantity]#', 
            '#[MachineTime]#', 'H', 'Submitted by Peakboard')),
      DETAIL_RETURN INTO @RETVAL;

EXECUTE FUNCTION 'BAPI_TRANSACTION_COMMIT'
{% endhighlight %}

![Peakboard Edit SAP data dialog for SAPSendConfirmation with an XQL statement calling BAPI_PRODORDCONF_CREATE_TT and a commit](/assets/2025-09-24/peakboard-hub-flow-sap-data-source.png)



### Write the confirmation processing script

Finally, we write the Building Blocks script that processes the confirmations in the Hub list:

![Peakboard Building Blocks function ProcessConfirmations looping over OpenConfirmations and setting State D or E per row](/assets/2025-09-24/peakboard-hub-flow-confirmation-script.png)

Here's how the script works:
1. Loop over each row in our Hub list data source. (Remember, the data source already filters for the confirmations that we still need to process.) For each row:
    1. Set our four variables to the values in the row.
    1. Reload our SAP data source, in order to execute the XQL command and send the order confirmation to SAP.
    1. Check the response status from SAP:
        * If the status is `I`, then the order confirmation succeeded. Set the state of the Hub list row to `D`, for *done*. Then, set the message of the Hub list row to SAP's response message.
        * Otherwise, the order confirmation failed. Set the state of the Hub list row to `E`, for *error*. Then, set the message of the Hub list row to SAP's response message.

## Deploy the Flow

Now, let's deploy our Flow. We add a periodic trigger and set it to 60 seconds. This means that the Flow will execute automatically every 60 seconds.

Next, we add two steps to run, whenever the Flow executes:
1. Reload the `OpenConfirmations` data source. This updates our Hub list data source, to ensure we have the latest data.
1. Run our list processing function.

![Peakboard Hub Flow ProcessConfirmations with a Periodic 60 second trigger, Reload of OpenConfirmations and Run function](/assets/2025-09-24/peakboard-hub-flow-periodic-trigger-steps.png)

Next, we deploy our Flow to a Hub instance.  And as you can see, our Flow now runs on regular basis:

![Peakboard Hub Flows page for ProcessConfirmations with green Periodic 60 sec, LoadList and RunFunction steps and Project Logs](/assets/2025-09-24/peakboard-hub-flow-execution-status.png)


## Result and conclusion

The following screenshot shows our Hub list after the first execution of the Flow. As you can see, one of the confirmations was submitted to SAP successfully, and the other one had an error (the Flow will automatically retry it, the next time it runs).

![Peakboard Hub list SAPConfirmations with two rows, one saved with State D and one failed with State E and an SAP message](/assets/2025-09-24/peakboard-hub-list-confirmations-status.png)

To keep our example simple, we didn't implement any complex error handling---we just re-send failed order confirmations forever. So an improvement could be to set up a counter for how many times we failed to send an order confirmation to SAP. And if the order fails 10 times, then we give up on it and send an email notification to someone. Another improvement could be to send an email if any error occurs at all.

Once you understand the basic design pattern, you can extend it however you like!