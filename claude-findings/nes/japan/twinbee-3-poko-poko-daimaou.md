# TwinBee 3 - Poko Poko Daimaou (J)

TwinBee 3 - Poko Poko Daimaou (Japan).nes

- MD5: 705ad6aaba5ed4d06c4d5b665851cca9
- SHA1: 3d451d7259866ac6a6e6956ea40d49abcbeaa758
- SHA256: a7fa9f07d4736158975a22e91bc689fc141787f915344a97bc0c365fefc7925b

## Secrets

### Music test

1. On the title screen press **Select** twice, so that the marker is on the third line, せってい (settings).
2. On **controller 2** hold **Up** and **Left**, and no other button there.
3. Keep holding and press **Start** on controller 1. MUSIC TEST opens instead of the settings.
4. **Up** and **Down** change the number, **B** plays, **A** stops. **Start** or **Select** goes back to the title.

Confirmed: tried in the emulator.

## Technical details

Mapper 22, 8x16K PRG, 16x8K CHR. NMI $F176, RESET $F0D0, IRQ $F1F0.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $FC39. Buttons in `$00`, `$01`, `$02`, `$04`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: MUSIC TEST. They can be part of an ordinary menu; no button code that leads to them was found.

### Secret: music test

Bank 4 $80C9, at the start of the title: `$3B` (held on controller 2) = $0A gives `$3C` = 5, the music test ($85E6, numbers 0 to 18; text $90, bank 2 $8FFB).

To test: watch `$3C` = 5.

Seen in MesenCE (26 December 2026): MUSIC TEST 00 opened from the settings line; `$3C` = 6 then. The routine at bank 4 $8098 is the start of the settings screen, not of the title. Held on the title or from power-on the buttons do nothing.
