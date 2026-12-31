# Golgo 13 - Dainishou - Icarus no Nazo (J)

Golgo 13 - Dainishou - Icarus no Nazo (Japan).nes

- MD5: a41bffe6189be4b96758ad91c6675ecf
- SHA1: d49aded258d2ec4a5da2686d875aa34e0b1092ef
- SHA256: fd46fcc2995e66a480dfebe55318a3cfcd92a02c127a82e895a3f804e6baa2a0

## Secrets

### Stage select

Start in any part of the game.

You need two controllers.

1. Start the game and wait for the title screen.
2. On controller 1, hold **Select** and keep it down.
3. On controller 2, press **A, B, A, B, ...** in turn, 16 presses in all, starting with A. Press no other button on controller 2.
4. STAGE SELECT appears. With **Up** and **Down** on controller 1 choose the stage, with **A** start it.

If you let go of Select or press a wrong button, the count starts again from 0. The code seems to work everywhere, not only on the title screen.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E65B, RESET $E040, IRQ $E44B.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DA45. Buttons in `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: stage select

The main loop at bank 7 $E0F6 calls $E191 in every frame, in every state of the game. $E191: if Select (20) is not held on controller 1 (`$06`), `$0377` becomes 0. Otherwise a new press on controller 2 (`$09`) is compared with $E1C4: `80 40` (A, B), entry `$0377` and 1. A right press raises `$0377`, a wrong one sets it to 0. At $10 = 16 the state `$74` becomes 5.

State 5 ($E1CC, table $E1DD) is the stage select. `$76` is the stage (0 to $28): Down lowers it, Up raises it. A starts state 7 with this stage.

The text STAGE SELECT is at bank 0 $A142.

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: STAGE SELECT. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

Seen in MesenCE (26 December 2026): on the opening picture the 16 presses with Select held opened STAGE SELECT, a long list that begins with VISUAL; `$74` = 5. A stage was not started from there.
