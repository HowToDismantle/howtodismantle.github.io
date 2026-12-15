---
layout: post
title: "How to read Modbus registers step by step with Peakboard"
description: "Reading Modbus registers in nine steps: find the register map, convert the address, set up the Peakboard data source, scale the values and spot wrong values."
date: 2023-03-01 00:00:00 +0000
tags: modbus
read_more_links:
  - name: Modbus TCP explained
    url: /modbus/modbus-tcp/
  - name: Modbus RTU explained
    url: /modbus/modbus-rtu/
  - name: Other Modbus topics
    url: /modbus/
faq:
  - q: How is a Modbus holding register read?
    a: "A holding register is read with function code 03. The client sends the unit ID, the function code, the zero-based start address and the number of registers, and the device answers with the 16-bit values. In Peakboard, the Modbus data source does this with the function code Read holding registers (0x03), and an address such as 40001 from a manual becomes start address 0."
  - q: What is needed to read Modbus data?
    a: "It takes the IP address of the device or gateway, the port, usually 502, the unit ID and the register map from the device manual, which says which value is in which table, at which address and in which unit. For RS485 devices, a gateway from Modbus RTU to Modbus TCP is needed as well."
  - q: Why does a Modbus read return the wrong value?
    a: "The most common causes are an address that is off by one, because the manual counts from 1 or uses the 40001 notation while the protocol starts at 0, the wrong data table, a missing scaling factor such as 0.1, a signed value read as unsigned, and 32-bit values whose two registers are combined in the wrong order."
permalink: /modbus/read-modbus-registers/
---
To read Modbus registers, a client sends a request with unit ID, function code, start address and quantity to the device and gets the raw register values back; in Peakboard, the Modbus data source does this, and the real work is finding the right data table, the zero-based address and the scaling factor in the device manual.

**Key takeaways**

- Every device has its own register map, so reading Modbus always starts with the device manual.
- The data table decides the function code: 01 for coils, 02 for discrete inputs, 03 for holding registers and 04 for input registers.
- Manuals often count addresses from 1 or use the 40001 notation, while Peakboard expects the zero-based protocol address.
- Raw values often need a factor such as 0.1, and values larger than 16 bits use two consecutive registers.

## Reading Modbus registers in nine steps

1. **Collect the connection data.** We note the IP address of the device, the port, almost always `502`, and the unit ID. For RS485 devices, the IP address is that of the gateway, and the unit ID is the bus address of the device. Our article on [Modbus RTU](/modbus/modbus-rtu/) shows such a setup.
2. **Find the register map in the manual.** The device manual lists every value with its data table, address, data type and unit. There is no way around this list, because Modbus itself does not define what is stored in which register.
3. **Determine the data table and the function code.** Measured values are usually in input registers or holding registers, digital states in coils or discrete inputs. The table decides the function code:

   | Data table | Function code for reading | Notation in manuals |
   |---|---|---|
   | Coils | 01 | 00001 to 09999 |
   | Discrete inputs | 02 | 10001 to 19999 |
   | Input registers | 04 | 30001 to 39999 |
   | Holding registers | 03 | 40001 to 49999 |

4. **Convert the address.** Peakboard expects the zero-based protocol address. If the manual says `40001`, that is holding register `0`, and `30010` becomes input register `9`. If the manual counts from 1 without a prefix, we subtract 1. If it already gives a hexadecimal or protocol address such as `0x0001`, we use it as it is.
5. **Create the Modbus data source.** In the Peakboard Designer, we add a Modbus data source and enter **Server (Slave)**, **Port** and **Unit ID**. Under **Specify details**, we select the **Function code**, the **Start address** and the **Number of datapoints**.
6. **Check the preview.** The preview on the right loads the values at once, without any control on the screen. It shows one column named after the start address, such as `Data_From_1`, with one row per datapoint. If the raw values roughly match what the device is measuring, address and table are right.

   ![Peakboard Modbus data source with function code 0x04, start address 1 and two datapoints, showing raw values 219 and 386](/assets/2024-04-24/030.png)

7. **Set the reload interval.** By default, the data source reloads every 90 seconds. That is enough for meter readings, but for live states of inputs and outputs we set it to one second.

   ![Peakboard Modbus data source reading 16 coils of a relay module from address 0 with a reload interval of one second](/assets/2026-10-05/peakboard-modbus-data-source-coils-slm-rly-16.png)

8. **Scale the values.** Many devices deliver integers with a fixed factor, such as the temperature in tenths of a degree. Instead of a script, we use the number format of the control with a multiplier such as `0.1`, the number of decimal digits and the unit as suffix. If the device delivers negative values, we check **Signed** in the data source.

   ![Peakboard number format with multiplier 0.1, one decimal digit and suffix °C that shows the Modbus raw value 219 as 21.9 °C](/assets/2024-04-24/040.png)

9. **Combine values larger than 16 bits.** A register has 16 bits. Larger values such as 32-bit counters or floating point numbers use two consecutive registers. We read both with **Number of datapoints** `2` and combine them in the order the manual gives, because some devices send the high word first and others the low word.

## Why a Modbus read returns wrong values

With Modbus, a wrong value is more common than an error message. The typical causes:

| Symptom | Cause | Fix |
|---|---|---|
| Value belongs to the neighboring register | Address off by one | Check whether the manual counts from 0 or from 1 |
| Value is ten or a hundred times too large | Scaling factor missing | Set the multiplier in the number format |
| Small negative values show up as numbers around 65,000 | Sign missing | Check **Signed** in the data source |
| 32-bit value is absurdly large | Word order swapped | Combine the two registers in the other order |
| Always zeros | Address with no hardware behind it, or wrong unit ID at the gateway | Verify the address with a real change on the device |

If the device does not answer at all or returns an exception code, the code helps:

| Exception code | Meaning | Typical cause |
|---|---|---|
| `0x01` | Illegal function | The device does not support this function code |
| `0x02` | Illegal data address | The address does not exist in this table |
| `0x03` | Illegal data value | The number of datapoints is too large |
| `0x0B` | Gateway target device failed to respond | The device behind the gateway does not answer, often a wrong unit ID or wrong serial settings |

A real example of how differently `0x02` and `0x07` have to be read, and how silent zeros happen, is in our article on the [Synergy Logic SLM-MX](/hardware/io-modules/synergy-logic-slm-mx/).

## Using the values and writing back

The values of the data source are available like any other table for texts, tiles, charts and conditional formatting. The data source itself does not write: coils and holding registers are written from a script on the shared connection, for example with `writesinglecoil` or `writesingleregister`.

## More Modbus articles

How Modbus TCP is built and what port 502 and the unit ID are about is explained in [Modbus TCP explained with a hands-on example in Peakboard](/modbus/modbus-tcp/). The way through RS485 and a gateway is shown in [Modbus RTU explained by reading a sensor from scratch](/modbus/modbus-rtu/). Registers, function codes and the basics of the protocol are on our [Modbus](/modbus/) page, and the Modbus data source itself is described on the [Peakboard Modbus page](https://www.peakboard.com/en/data-connection/modbus).
