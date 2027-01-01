# Palamedes (U)

Palamedes (USA).nes

- MD5: 971cbfc5c7207edfceec8ab55c5a00e5
- SHA1: 4e1829eafe317465022505afdd4f090c644e6fa7
- SHA256: 70892ba72d843766ab93dc37d402990461f6a22033633d549011f1c43d7ff76f

## Secrets

### Sound test

1. Wait for the title screen.
2. Hold **A** and **B** on **controller 2**.
3. While you hold them, press **Start** on controller 1. The SOUND TEST opens.
4. **Up** and **Down** choose a tune. **A** or **Start** plays it, **B** stops it. Choose EXIT to go back to the title.

Confirmed: tried in the emulator.

### Demo test (see the ending)

This shows the little scenes after a stage and the ending.

1. Wait for the title screen.
2. Hold **A** and **Right** on **controller 2**.
3. While you hold them, press **Start** on controller 1. The DEMO TEST opens.
4. Choose STAGE CLEAR 1, 2 or 3, LEVEL CLEAR or ENDING and press **A** or **Start**. EXIT goes back.

Confirmed: tried in the emulator.

LEVEL SELECT is an ordinary menu of the game, not a secret. The [Japanese version](../../japan/p-t/palamedes.md) has the same two tests.

## Technical details

Mapper 1, 2x16K PRG, 4x8K CHR. NMI $C055, RESET $BFD0, IRQ $C0C1.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 1 $C1FF. `$04` / `$05` = new buttons of controller 1 / 2, `$06` / `$07` = held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Words in the program

These words were found as text: LEVEL SELECT, SOUND TEST. They can be part of an ordinary menu; no button code that leads to them was found.

### Secrets: sound test and demo test

When Start is pressed on the title, bank 1 $C935 looks at the buttons held on controller 2 (`$07`):

- A+B (`and #C0; cmp #C0`): `$48` = $1D, sound test. Screen program $CC43, controls $AB81.
- $C942, A+Right (`and #81; cmp #81`): `$48` = $1E, demo test. Screen program $CC46, controls $ABD6.

State table: $C8CB. LEVEL SELECT belongs to the ordinary menu.

To test: watch `$48` for $1D and $1E.

Seen in MesenCE (26 December 2026): SOUND TEST (`$48` = $1D) and DEMO TEST (`$48` = $1E) opened. DEMO TEST lists STAGE CLEAR 1 to 3, LEVEL CLEAR, ENDING and EXIT; the lines were not started.

Read again on 31 December 2026: the other places are the menus and the game. The title looks at controller 2 only for these two tests. Reset ($BFD0) looks at no buttons.
