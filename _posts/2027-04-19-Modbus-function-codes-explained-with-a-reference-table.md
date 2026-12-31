---
layout: post
title: "Modbus function codes explained with a reference table"
description: "Modbus function codes in one reference table: what codes 1 to 43 do, the difference between function code 3 and 4, exception codes and how Peakboard uses them."
date: 2023-03-01 00:00:00 +0000
tags: modbus
read_more_links:
  - name: Modbus register types and addresses
    url: /modbus/modbus-register/
  - name: Read Modbus registers step by step
    url: /modbus/read-modbus-registers/
  - name: Other Modbus topics
    url: /modbus/
faq:
  - q: What are Modbus function codes?
    a: "A Modbus function code is the one-byte number in every request that tells the device what to do, for example 03 to read holding registers or 05 to write a single coil. The code also decides which of the four data tables is used. In an error response, the device returns the function code plus 0x80, followed by an exception code."
  - q: What is function 3 and 4 in Modbus?
    a: "Function code 3 reads holding registers and function code 4 reads input registers. Both return 16-bit values, but from different data tables: holding registers can also be written and usually hold setpoints and configuration, while input registers are read-only and usually hold measured values. The device manual says which table a value is in."
  - q: How many Modbus function codes are there?
    a: "The Modbus specification defines 19 public function codes, plus sub-functions such as Read Device Identification inside code 43. The code byte allows values from 1 to 127, of which 65 to 72 and 100 to 110 are reserved for user-defined codes. In practice, eight codes cover almost everything: 01 to 06, 15 and 16."
permalink: /modbus/modbus-function-codes/
---
A Modbus function code is the number in every Modbus request that tells the device what to do and which data table to use, for example 01 to read coils, 03 to read holding registers, 04 to read input registers or 16 to write several registers; the specification defines 19 public codes, and eight of them cover almost every real application.

**Key takeaways**

- The function code is one byte in every request and decides both the action (read or write) and the data table.
- Eight codes cover almost everything: 01 to 04 for reading, 05 and 06 for writing single values, 15 and 16 for writing several values.
- Function code 3 reads holding registers and function code 4 reads input registers; which one fits depends on the device's register map.
- If a request fails, the device answers with the function code plus 0x80 and an exception code that explains the problem.

## What are Modbus function codes?

Every Modbus request consists of the unit ID, a function code and the data. The function code is a single byte. It decides what the device does: read or write, one value or several, and in which of the four data tables. A request to read two holding registers starting at address 0 looks like this in Modbus TCP:

| Part | Bytes | Meaning |
|---|---|---|
| MBAP header | `00 01 00 00 00 06 01` | Transaction 1, protocol 0, 6 bytes follow, unit ID 1 |
| Function code | `03` | Read holding registers |
| Start address | `00 00` | Register 0 |
| Quantity | `00 02` | Two registers |

The device answers with the same function code, the number of data bytes and the values, for example `03 04 00 DB 01 82` for the values 219 and 386.

## Modbus function code reference table

The following table lists all public function codes of the Modbus application protocol specification.

| Code (dec) | Code (hex) | Name | Data table | Note |
|---|---|---|---|---|
| 1 | `0x01` | Read Coils | Coils | Up to 2,000 bits per request |
| 2 | `0x02` | Read Discrete Inputs | Discrete inputs | Up to 2,000 bits per request |
| 3 | `0x03` | Read Holding Registers | Holding registers | Up to 125 registers per request |
| 4 | `0x04` | Read Input Registers | Input registers | Up to 125 registers per request |
| 5 | `0x05` | Write Single Coil | Coils | `FF 00` switches on, `00 00` switches off |
| 6 | `0x06` | Write Single Register | Holding registers | One 16-bit value |
| 7 | `0x07` | Read Exception Status | Device | Serial line only |
| 8 | `0x08` | Diagnostics | Device | Serial line only, with sub-functions |
| 11 | `0x0B` | Get Comm Event Counter | Device | Serial line only |
| 12 | `0x0C` | Get Comm Event Log | Device | Serial line only |
| 15 | `0x0F` | Write Multiple Coils | Coils | Up to 1,968 bits per request |
| 16 | `0x10` | Write Multiple Registers | Holding registers | Up to 123 registers per request |
| 17 | `0x11` | Report Server ID | Device | Serial line only |
| 20 | `0x14` | Read File Record | File records | Rarely used |
| 21 | `0x15` | Write File Record | File records | Rarely used |
| 22 | `0x16` | Mask Write Register | Holding registers | Changes single bits with an AND and an OR mask |
| 23 | `0x17` | Read/Write Multiple Registers | Holding registers | Writes and reads in one request |
| 24 | `0x18` | Read FIFO Queue | Holding registers | Rarely used |
| 43 | `0x2B` | Encapsulated Interface Transport | Device | Sub-function 14 (`0x0E`) reads the device identification, such as vendor and product code |

Not every device supports every code. A simple sensor often only knows 03 or 04, and an I/O module typically supports 01, 02, 05 and 15. The device manual lists the supported codes.

## The eight function codes used in practice

| Task | Coils | Discrete inputs | Input registers | Holding registers |
|---|---|---|---|---|
| Read | 01 | 02 | 04 | 03 |
| Write one value | 05 | | | 06 |
| Write several values | 15 | | | 16 |

Discrete inputs and input registers can only be read. Writing is possible only for coils and holding registers.

## Function code 3 and 4: holding or input registers?

Function code 3 and 4 both read 16-bit registers, but from different tables. **Function code 3** reads holding registers, which can also be written and usually hold setpoints, configuration and, on many devices, measured values as well. **Function code 4** reads input registers, which are read-only and hold measured values.

Which code is right depends only on the device. Many energy meters put all their values in holding registers, while many sensors use input registers. If the manual gives addresses such as `40001`, the value is a holding register and needs code 3; addresses such as `30001` mean input registers and code 4. If the wrong code is used, the device usually answers with exception code `0x02` or returns unrelated values.

## Exception responses and exception codes

If a device cannot carry out a request, it returns the function code with the highest bit set, so `0x03` becomes `0x83`, followed by an exception code:

| Exception code | Name | Meaning |
|---|---|---|
| `0x01` | Illegal Function | The device does not support this function code |
| `0x02` | Illegal Data Address | The address or address range does not exist |
| `0x03` | Illegal Data Value | A value in the request is not allowed, for example a quantity that is too large |
| `0x04` | Server Device Failure | An error occurred in the device while processing the request |
| `0x05` | Acknowledge | The request was accepted but takes longer |
| `0x06` | Server Device Busy | The device is busy, the request should be repeated later |
| `0x08` | Memory Parity Error | Error while reading a file record |
| `0x0A` | Gateway Path Unavailable | The gateway has no path to the target device |
| `0x0B` | Gateway Target Device Failed to Respond | The device behind the gateway did not answer |

Some devices also return `0x07`, which older versions of the specification called Negative Acknowledge. Our article on the [Synergy Logic SLM-MX](/hardware/io-modules/synergy-logic-slm-mx/) shows how `0x02` and `0x07` point to completely different problems.

## Function codes in Peakboard

The Peakboard Modbus data source reads with the four read codes: in the field **Function code**, we choose `Read coils (0x01)`, `Read discrete inputs (0x02)`, `Read holding registers (0x03)` or `Read input registers (0x04)`.

![Peakboard Modbus data source with the function code Read input registers 0x04 selected to read temperature and humidity](/assets/2024-04-24/030.png)

Writing is done from a script on the shared connection: `writesinglecoil` corresponds to function code 05 and `writesingleregister` to function code 06. All steps from the manual to the right value are in [How to read Modbus registers step by step with Peakboard](/modbus/read-modbus-registers/).

## More Modbus articles

What the four data tables are and how addresses such as 40001 are converted is explained in [Modbus register types and addresses explained](/modbus/modbus-register/). The protocol as a whole is introduced on our [Modbus](/modbus/) page, and the Modbus data source itself is described on the [Peakboard Modbus page](https://www.peakboard.com/en/data-connection/modbus).
