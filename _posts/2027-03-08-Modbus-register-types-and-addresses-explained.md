---
layout: post
title: "Modbus register types and addresses explained"
description: "Modbus registers explained: coils, discrete inputs, input and holding registers, what address 40001 means and how values span several registers."
date: 2023-03-01 00:00:00 +0000
tags: modbus
read_more_links:
  - name: Modbus function codes reference table
    url: /modbus/modbus-function-codes/
  - name: Read Modbus registers step by step
    url: /modbus/read-modbus-registers/
  - name: Other Modbus topics
    url: /modbus/
faq:
  - q: What are the 4 types of Modbus registers?
    a: "Modbus organizes the data of a device in four tables: coils are single bits that can be read and written, discrete inputs are single bits that can only be read, input registers are 16-bit values that can only be read, and holding registers are 16-bit values that can be read and written. Each table has its own address range starting at 0."
  - q: What is the difference between a coil and a holding register?
    a: "A coil is a single bit, on or off, and usually switches a digital output such as a relay. A holding register is a 16-bit value from 0 to 65535 and holds numbers such as setpoints, configuration values or measured values. Both can be read and written, coils with function codes 01, 05 and 15, holding registers with 03, 06 and 16."
  - q: What does Modbus address 40001 mean?
    a: "40001 is the classic Modicon notation for the first holding register. The leading 4 stands for the holding register table and 0001 for the first register, counted from 1. On the wire, this register has the protocol address 0, so in Peakboard and most other clients it is read with function code 03 and start address 0."
permalink: /modbus/modbus-register/
---
Modbus registers are the numbered memory cells in which a device offers its data, organized in four tables: coils and discrete inputs hold single bits, input registers and holding registers hold 16-bit values, and an address such as 40001 is the classic notation for the first holding register, which has the protocol address 0.

**Key takeaways**

- Every Modbus device has four data tables: coils, discrete inputs, input registers and holding registers.
- Coils and holding registers can be read and written, discrete inputs and input registers can only be read.
- Manuals often use the Modicon notation, where the first digit names the table and counting starts at 1, so 40001 is holding register 0.
- A register holds 16 bits; larger values such as 32-bit floats use two consecutive registers, and the word order differs between devices.

## The four Modbus register types

| Register type | Size | Access | Read with | Write with | Typical content |
|---|---|---|---|---|---|
| Coils | 1 bit | Read and write | 01 | 05, 15 | Relays, digital outputs, on and off commands |
| Discrete inputs | 1 bit | Read only | 02 | | Switches, sensors, digital inputs |
| Input registers | 16 bits | Read only | 04 | | Measured values such as temperature or current |
| Holding registers | 16 bits | Read and write | 03 | 06, 16 | Setpoints, configuration and, on many devices, measured values |

Each table has its own address range, from 0 to 65535 in theory. Holding register 0 and input register 0 are therefore two different values. Which table a value is in, and at which address, is decided by the vendor and listed in the device manual. The function codes are explained in our [reference table of Modbus function codes](/modbus/modbus-function-codes/).

## Coil or holding register?

A **coil** is a single bit. It is either on or off, and it typically switches something: a relay, a lamp, a valve. A **holding register** holds a number between 0 and 65535, or between -32768 and 32767 when it is read as a signed value. It typically holds a setpoint, a speed, a configuration value or a counter. Both can be written, but with different function codes, and a coil cannot hold a number.

Some devices also map single bits into registers, for example 16 digital inputs packed into one holding register. The manual says which bit stands for which channel.

## Modbus addresses: 40001 and the zero-based address

Two notations for the same register are in use, and mixing them up is the most common Modbus mistake.

**The protocol address** is what travels in the request. It starts at 0 in every table. Peakboard and most modern clients expect this address.

**The Modicon notation** is used in many manuals. The first digit names the table, and the register number is counted from 1:

| Notation in the manual | Table | Function code | Protocol address |
|---|---|---|---|
| `00001` | Coils | 01 | 0 |
| `10001` | Discrete inputs | 02 | 0 |
| `30001` | Input registers | 04 | 0 |
| `30010` | Input registers | 04 | 9 |
| `40001` | Holding registers | 03 | 0 |
| `40100` | Holding registers | 03 | 99 |
| `400001` | Holding registers (six-digit notation) | 03 | 0 |

The six-digit notation such as `400001` to `465536` works the same way and exists because the five-digit form only covers 9,999 registers per table. Some manuals give no prefix at all but still count from 1, and others give the protocol address directly, often in hexadecimal such as `0x0010`. When in doubt, the first test read shows it: if the value belongs to the neighboring register, the address is off by one.

## How to find the Modbus address of a device

"Modbus address" can mean two different things:

- **The device address**, the unit ID, which selects a device on an RS485 bus or behind a gateway. It is set on the device, with DIP switches, a configuration tool or a front panel, and is often 1 by default.
- **The register address** of a value inside the device. It comes from the register map in the device manual or from the vendor's configuration tool.

Configuration tools often show the register map directly. The Advantech ADAM-6051 tool, for example, lists the coils and holding registers with their base address counted from 1, so the DO status at base `0017` is read with start address 16:

![Advantech ADAM-6051 configuration tool listing coil and holding register base addresses for reading in Peakboard](/assets/2026-05-11/advantech-adam-6051-modbus-register-address-configuration.png)

If there is no documentation at all, a client can probe the address ranges. A device that answers with exception code `0x02` for an address does not have a register there.

## Values larger than 16 bits

A register holds exactly 16 bits. Everything else is built from several registers:

| Data type | Registers | Note |
|---|---|---|
| 16-bit integer, unsigned | 1 | 0 to 65535 |
| 16-bit integer, signed | 1 | -32768 to 32767 |
| 32-bit integer | 2 | For counters such as energy in Wh |
| 32-bit float | 2 | IEEE 754, common in energy meters |
| 64-bit integer or float | 4 | Rare |
| Text | 1 per 2 characters | Device names, serial numbers |

The order of the registers is not standardized. Some devices send the high word first (big endian), others the low word first (word swap). If a 32-bit value looks absurd, swapping the two registers usually fixes it. Many devices also scale integers with a fixed factor, so a temperature of `219` means 21.9 °C.

## Reading registers in Peakboard

In the Peakboard Modbus data source, the register type is selected through the function code, and the **Start address** is the zero-based protocol address. The **Signed** checkbox reads values as signed integers.

![Peakboard Modbus data source reading two input registers from protocol address 1 with function code 0x04 and a Signed option](/assets/2024-04-24/030.png)

All steps from the manual to a correctly scaled value are in [How to read Modbus registers step by step with Peakboard](/modbus/read-modbus-registers/).

## More Modbus articles

The function codes that read and write these tables are listed in [Modbus function codes explained with a reference table](/modbus/modbus-function-codes/). The protocol as a whole is introduced on our [Modbus](/modbus/) page, and the Modbus data source itself is described on the [Peakboard Modbus page](https://www.peakboard.com/en/data-connection/modbus).
