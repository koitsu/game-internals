# Rocket Ranger (U)

Rocket Ranger (USA).nes

- MD5: 980693824c82286e03cf1afa8b4b53a1
- SHA1: 0e5f9598e6bc408866bf58a2ae31f6e771a7aac0
- SHA256: c6b004c20e6a696c950504b7be78851011bf7187dbad2ddb313e4699ebd566a4

## Secrets

### Everything in the rocket lab

1. In the war room send all five agents to the **United States**, the country where the first one begins.
2. On the map with the agents hold **Select + Start**.
3. By the code a text appears (You now have full access to the rocket lab) and you have all rocket parts and 200 units of fuel.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $D71E, RESET $C000, IRQ $FFF9.

Status: **from code.** Nothing was run.

Buttons: `$12` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Rocket lab

Bank 15 $C92A: `$0276`-`$027A` must all be $0B, then `$12` and $20, and $10. `$02A8` = 5, `$0206` = $C8. That country $0B is the United States is read from the start position of the first agent.
