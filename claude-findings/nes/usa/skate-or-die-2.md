# Skate or Die 2 - The Search for Double Trouble (U)

Skate or Die 2 - The Search for Double Trouble (USA).nes

- MD5: 266497b0f0293beecfe5de4889fd36d5
- SHA1: 2f87b005278e19015a6cb2c269033113031cf2c7
- SHA256: 8268cfc29f1be3fa7cf2ade7d9aedf04a6af7ba03019faf44a97305e285f32a8

## Secrets

### Jump into special events with controller 2

This is probably a test code of the makers.

1. During the adventure levels press **Start, A, Select, B** on **controller 2**.
2. Then press one of these on controller 2:

| Last button | What you get |
|---|---|
| **Right** | the shopping mall, with a countdown from 2:00 |
| **Left** | the beach with a boardwalk, where you collect 16 things |
| **Up** | a grey warehouse |

After a wrong button start again. In the wrong level the event may look broken.

Confirmed: tried in the emulator in the first level.

## Technical details

Mapper 1, 16x16K PRG, 16x8K CHR. NMI $CADD, RESET $C4B3, IRQ $D02A

Status: **from code; all three events were run in MesenCE, in the first level.**

Pad routine: bank 15 $C45F, read until three readings agree. Held $49/$4A.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Secret: controller 2 starts level events

During the adventure levels, press on **controller 2**:

**Start, A, Select, B**, then one of:

| Last button | What it starts |
|---|---|
| Right | the shopping mall: the event the game starts itself when $0354 is 2 or 3 ($BA45, $EF64) |
| Left | the beach: the event for $0354 = 4 or 5 ($B89C): 16 things to collect, with a counter that starts at 16 |
| Up | the grey warehouse: the event for $0354 = 6 and up ($CABF, code in bank 8 $B00A) |

$0354 looks like the level number. The game's own start-up code at $CA1F-$CA3C picks between the same three routines, so this is very likely a test code for trying each level's special part. Using one on the wrong level may look broken.

How it works: bank 0 $AA97-$AAE6 compares controller 2 with the table at $AB0B (10 80 20 40) and counts in $05A7. Holding the last button does no harm, but a wrong button starts over. It only runs while $5E is 0.

Seen in MesenCE, in the first level:

| Last button | What appears |
|---|---|
| Right | a shopping mall with a bookshop, a counter D 12 and a countdown from 2:00 |
| Left | the beach with a boardwalk and a counter P 16; it went to 15 after one thing was collected |
| Up | a grey warehouse |

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $AA17 | Start | pause |
| $AA88 | Select | opens another screen |
