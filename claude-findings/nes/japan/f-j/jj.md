# JJ (J)

JJ (Japan) (Famicom 3D System).nes

- MD5: e1b95707ad4f4516009977fcb84dd0b2
- SHA1: 8787ea6b987fc091c13b1e8e778af3b1df4db8a9
- SHA256: 6b3d546d369ee4189f1f95fc2273c4d95fdba1a4c9223aaa1b1c9942f50599fb

## Secrets

### Double speed

1. On the title screen press **B** exactly four times.
2. Hold **Up + Left** and press **Start**.
3. The game runs at twice the speed.

Confirmed: tried in the emulator.

### Go on in the last world

After you have lost, hold **A** on the title screen and press **Start**. You begin in the world you reached last.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $FFC0, RESET $FF00, IRQ $FEEC.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 6 $8962, controller 1 only. Held buttons in `$25`. Presses are counted: A in `$27`, B in `$28`, Select in `$2A`, Start in `$29`. Bank 5 $8158 reads the first four buttons again and looks at B and Start, for the opening.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Read again in the code (26 December 2026)

Both codes are on the title screen. This is the same program as [3-D WorldRunner](../../usa/0-9/3-d-worldrunner.md): in bank 6, which reads the buttons, only 19 bytes differ (the port of the 3-D glasses, a name and one number).

`$28` counts the presses of **B** on the title; it must be 4. At Start bank 6 $8911 looks at the held buttons `$25`: with Up + Left `$E4` = 2, and bank 7 $CA6D gives `$70` = 2, the speed. A + Start keeps the world `$EE`. Select switches the 3-D picture on and off (`$EF`).

To test: title, B four times (`$28` = 4), Up + Left held, Start: `$E4` = 2, in the game `$70` = 2.

Seen in MesenCE (26 December 2026): title, B four times (`$28` = 4), Up + Left held + Start: `$E4` = 2. While running `$70` = 2; in a normal game it was 1.

Seen in MesenCE (26 December 2026): on the title `$EE` was set to 3 by hand. A + Start: WORLD 4 - 1. Start alone: WORLD 1 - 1.

The other uses of the buttons are steering, jumping (A, $8E0F and $8E38), shooting (B) and the pause (Start). The words THIS IS A TEST are in bank 5 at $99F0; no address that we could find points to them. Reset looks at no buttons.
