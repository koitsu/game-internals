# Smash T.V. (U)

Smash T.V. (USA).nes

- MD5: 57973cc1255448facf57f53281d7e863
- SHA1: dcd64d1bc14b8a32a86b4554b00bc37ec42992ff
- SHA256: a071db0e688c73c6569074ff43013f81c7ce66de1c732efddc6faa0ecd90f1e0

## Secrets

### Choose the starting circuit

1. On the screen where you choose the controls, press **Start** to go on. While it fades out hold exactly **B + Down**.
2. The screen CIRCUIT WARP! opens. Choose circuit 1 to 3 with **Up** and **Down** and press **Start**.

Confirmed: tried in the emulator.

### Skip the enemies in a room

1. Hold exactly **A + Select** as a room starts.
2. No enemies come. After a short wait the room counts as cleared.

Confirmed: tried in the emulator.

For both secrets you can use controller 1 or 2.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E0F5, RESET $E000, IRQ $E168

Status: **from code; both secrets were run in MesenCE.**

Pad routine: bank 7 $E1A9. Held $0270-$0273 (four controllers), new $0278-$027B.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Secret: choose the starting circuit

After the control menu, hold exactly **B + Down** while the menu fades out. A screen appears where Up and Down pick one of three circuits ($0293 = 0 to 2) and Start accepts.

The check is $E0AA; the screen is bank 1 $A0BA/$A0F5. Controllers 1 and 2 are combined, so the two buttons may be on either.

Seen in MesenCE: the screen says CIRCUIT WARP! and lists circuits 1 to 3. The chosen one, circuit 2, starts.

### Secret: skip the enemies in a room

Hold exactly **A + Select** as a room starts. The room is set up without any enemies.

- $A17A clears the counters $028C (waves to come) and $028E (enemies alive). At $A19B it returns at once if the buttons are $A0, before the room's enemy list is read.
- The main loop ($F163) calls the room-finished routine $FD79 whenever both counters are 0. The room therefore counts as cleared after a short wait.

This makes it a skip-the-room cheat. Controllers 1 and 2 are combined here too.

Seen in MesenCE: no enemies come in arena 1, and the MAP ONE screen follows right away. Without the buttons the enemies come.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $A03B, $A089 | D-pad, Start | control menu |
| $FEB3 | Start on controller 2 or 4 | second player joins a game in progress |
| $F171 | Start | pause |
