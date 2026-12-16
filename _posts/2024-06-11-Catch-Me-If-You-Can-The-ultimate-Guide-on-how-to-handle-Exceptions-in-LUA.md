---
layout: post
title: "Lua try catch with pcall and error handling in Peakboard - Catch Me If You Can"
seo_title: "Lua try catch with pcall and error handling in Peakboard"
description: "Lua has no try catch, but pcall and the Peakboard trycatch function catch errors in scripts and Building Blocks. With code examples and a download."
date: 2024-06-11 12:00:00 +0200
tags: lua
image: /assets/2024-06-11/title.png
read_more_links:
  - name: More fancy Lua articles
    url: https://how-to-dismantle-a-peakboard-box.com/development/lua/
  - name: Expect the unexpected - How to handle SAP exceptions in Lua scripting
    url: /sap/exception-handling-lua/
  - name: Lua Documentation - Error Handling and Exceptions
    url: https://www.lua.org/pil/8.4.html
downloads:
  - name: ExceptionHandling.pbmx
    url: /assets/2024-06-11/ExceptionHandling.pbmx
redirect_from:
  - /Catch-Me-If-You-Can-The-ultimate-Guide-on-how-to-handle-Exceptions-in-LUA.html
faq:
  - q: Does Lua have try catch?
    a: "No. Lua has no try catch statement. Errors are caught with the pcall function, which runs code in protected mode and returns false plus the error message when an error occurs. In Peakboard, the trycatch function and the try/catch Building Block follow the same pattern."
  - q: How do we handle exceptions in Lua?
    a: "The code that may fail goes into a function that is called with pcall or xpcall, and the first return value tells whether it ran without an error. In Peakboard scripts, trycatch returns a success flag and a result object whose message and type attributes describe the error."
  - q: What is pcall in Lua?
    a: "pcall stands for protected call. It calls a function and catches any error raised inside it, so the script keeps running. On success it returns true followed by the results of the function, on failure it returns false and the error object."
permalink: /development/lua/try-catch/
---
Lua has no built-in try catch statement: standard Lua catches errors with `pcall`, and Peakboard adds its own `trycatch` function that runs the monitored code and returns a success flag plus a result object with the error message and type. In this article, we use Lua try catch in Peakboard scripts and in Building Blocks, with examples for a Lua error and a failed SQL Server connection.

Things often don't turn out as we expect them to, and they end up breaking unexpectedly---this is true for everyday life, as well as for software. We won't deal with real life problems in this article, but we will tackle exceptions in code.

When code breaks, we say that an exception occurs. And when the program expects this to happen, it can "catch" the exception and react accordingly. For example, it can present the user with an error message, or it can retry the action that caused the exception.

A couple of months ago, we discussed [exception handling in the context of SAP](/sap/exception-handling-lua/). In this article, we'll discuss exception handling in Lua.

## Exceptions in Lua code

In most modern programming languages, there's a special block that can catch exceptions and handle them (like try-catch in C#). In Lua, it's a bit different. In Lua, we need to encapsulate the code in a `pcall` function. The technical details are well explained in the [Lua docs on error handling](https://www.lua.org/pil/8.4.html). It looks more complicated than it really is. Consider this example of error handling in LUA:

{% highlight lua %}
local success, result = trycatch(function()

--- Here is the actual code to be monitored

end)

if success then
  -- Everything work as expected
else
   -- The execution failed 
   peakboard.log(result.message)
   peakboard.log(result.type)
end
{% endhighlight %}

The actual code is monitored, and the function returns two variables:
* `success`, a boolean that tells us if there was an exception or not.
* `result`, an object that contains information about the exception, if there was one. It has the following attributes:
  * `message`, the error message.
  * `type`, the exception type. Apart from the type that happens in an SAP context, there are two possible types:
    * `LUA`, which means the exception happened within the Lua code. For example, trying to access a non-existent element in a list.
    * `SYS:XXX`, which is set when the exception `XXX` happens somewhere in the runtime environment. For example, when we try to connect to a data server that doesn't respond, it's set to `SYS:SqlException`. By looking at `XXX`, we can even distinguish between different types or sources of runtime exceptions.

Here's a real-world example of trying to connect to a non-existent SQL Server:

{% highlight lua %}
local success, result = trycatch(function()
      local con = connections.getfromid("bwV8uGLHlHv9ZgAc5FtzmqRrspU=")
      con.open()
      con.executenonquery('INSERT INTO [Machines] ([MachineName]) VALUES (\'MyMachine\')')
      con.close()
end)

if success then
   screens['Screen1'].txtOutput.text = 'Everything is good!'
else
   screens['Screen1'].txtOutput.text = 'Type: ' .. result.type .. '\nMessage: ' .. result.message
end
{% endhighlight %}

And here's the result in the final Peakboard app:

![Peakboard app showing a caught SYS:SqlException with the message that the SQL Server was not found or was not accessible](/assets/2024-06-11/010.png)

Let's check out another example that generates a `LUA` and not a `SYS` exception by accessing a non-existent data artifact.

{% highlight lua %}
local success, result = trycatch(function()
      local Dummy = ''
      Dummy = data.MyEmptyList[5].Column_1
end)

if success then
   screens['Screen1'].txtOutput.text = 'Everything is good!'
else
   screens['Screen1'].txtOutput.text = 'Type: ' .. result.type .. '\nMessage: ' .. result.message
end
{% endhighlight %}

And the result:

![Peakboard app showing a caught Lua error of type LUA: cannot access field of PeakboardListElementUserData userdata](/assets/2024-06-11/020.png)

## Lua exceptions and pcall in standard Lua

In Lua, an exception is simply an error that is raised, either by the runtime, for example when a script indexes a `nil` value, or on purpose with the `error` function. Standard Lua catches errors with `pcall` (protected call): it runs a function and, instead of stopping the script, returns `false` and the error message if an error occurs.

{% highlight lua %}
local ok, err = pcall(function()
  error("Machine not found")
end)

if not ok then
  print("Caught error: " .. err)
end
{% endhighlight %}

`error` can raise a string or any other value, such as a table with an error code, and `pcall` hands that value back unchanged. With `xpcall`, a message handler runs before the error is returned, for example `debug.traceback` to record where the error happened. In Peakboard scripts, the `trycatch` function shown above covers the same use case and also tells us whether the error came from the Lua code or from the runtime environment.

## Try/catch in Building Blocks

The following screenshot shows the same example from earlier, but made with Building Blocks instead. The actual code is put into the try/catch frame (marked with **1**). There are two branches---one for success and one for failure. There are also three generated variables that can be used in case of a failure (marked with **2**). **Error message** and **type** is the same as the Lua example above. **Code** is only used in an SAP context.

![Peakboard Building Blocks try-catch frame running an SQL INSERT into Machines, with errmsg, errtype and errcode on failure](/assets/2024-06-11/030.png)

## Conclusion

Catching exceptions makes sense in a lot of contexts because it allows you to build apps that can react to unexpected events. With the built-in functions in Peakboard in both Building Blocks and pure Lua, it's quite easy to wrap code in try/catch blocks and handle any errors that pop up.

## More Lua articles

Reading values from JSON in Lua scripts is covered in our article on [JPath in Peakboard scripts](/development/lua/jpath/), and errors raised by SAP calls are handled in [SAP exception handling in Lua](/sap/exception-handling-lua/). All Lua articles are in our [Lua](/development/lua/) folder.
