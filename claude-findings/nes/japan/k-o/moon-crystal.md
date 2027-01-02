# Moon Crystal (J)

Moon Crystal (Japan).nes

- MD5: 57f95b7133721ff32c5c5aaa10448f14
- SHA1: e2c69fcd38538ee38b7138a752936ec9fc827664
- SHA256: db3cf74d84b692c528761335563f7e8b02c8826f7d2e18adc4cb12bd6ffb8ab0

## Secrets

### Choose the stage

1. Hold **Up** on **controller 2** while you switch the console on or press **Reset**, and keep it held until the words MOON CRYSTAL STAGE 1 appear.
2. On controller 1, **Right / Left** choose the stage: 1 to 9, and then A.
3. Press **Start**.

Confirmed: tried in the emulator with stages 3, 6 and A. Stage A began with the card of STAGE 7. Up on controller 1 does nothing.

### Give orders to the boss of stage 5

The boss of stage 5 is a giant who throws rocks. In this fight press **B**, **A** or **Down** on **controller 2**, and he throws at once. Each of the three buttons starts a different throw. He also goes on fighting by himself.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $C159, RESET $E010, IRQ $F000.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 15 $D8F0. New buttons in `$17` (controller 1) and `$18` (controller 2), held ones of controller 1 in `$19`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Stage select

Bank 15 $C10E reads the pads once after Reset. Up on controller 2 (`$18` and $08) makes `$34` = 1; bank 4 $8104 then jumps to $82CC, the page with the stage number.

### The boss

Bank 9 $87D5: a new B, A or Down of controller 2 sets `$0604` = 1 and the kind of throw in `$0620` (0, 1 or 2).

Seen in MesenCE (1 January 2027): the boss room was reached by changing the first room in the emulator's memory. After each press of controller 2 a throw followed; in a run without presses there was none at these moments.

Left over: bank 8 $8C07 plays a sound with A on controller 2, but nothing calls it. The other uses of the buttons are ordinary: menus, movement, attack and pause.
