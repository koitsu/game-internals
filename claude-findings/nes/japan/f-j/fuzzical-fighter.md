# Fuzzical Fighter (J)

Fuzzical Fighter (Japan).nes

- MD5: 37d01381ea61fd73c01279411c093d88
- SHA1: 803c3315f65542f80ba6ba5b57760f5a70bd6b0a
- SHA256: 00eed4513a6f9a684713018a167d3ae971a30bbda19017f8c3e3cf47525a7287

## Secrets

### Test menu: choose the stage

1. On the title screen hold **A + B** on controller 2 and **A** on controller 1.
2. Press **Select** on controller 1. The screen "Hyper Debuggers Mode" opens.
3. **Up** and **Down** choose the line, **Left** and **Right** change the number.
4. **Start** begins at that stage. **A** plays the sound. **Select** opens a check of the graphics.

If the sound number is **0B** when you press Start, you also get very strong values.

Confirmed: tried in the emulator. (Stage 2 was started. The sound number 0B was not tried.)

### Special passwords

Choose PASSWORD on the title screen.

| Password | What you get |
|---|---|
| **1214** | stage 1 with the best equipment |
| **2082** | the last stage with nearly the best equipment |
| **7240** | stage 1 with a different value; what it means is not known |
| 9290, 8009, 0720, 9025, 0127, 7013, 0926, 3280 | stages 1 to 8 (probably the normal passwords of the game) |

Not tried yet: this comes from reading the game's code.

### Enter the stage from anywhere on the map

On the map hold exactly **B + Select**. You go into the current stage without walking there.

Not tried yet: this comes from reading the game's code.

### Colour editor

1. During play press **Up** on controller 2. The game waits.
2. Press **A, B, Up, Down** on controller 1. An editor for the colours opens.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C06D, RESET $FFD0, IRQ $C15C.

Status: **from code; run in MesenCE.**

Buttons: `$F8`/`$F9` new, `$F6`/`$F7` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

- Bank 5 $94A3: `$F8` Select, `$F7` = 3, `$F6` A or B -> menu at bank 7 $F69F. Strong values: $F7A4.
- Passwords: list at bank 5 $96C2, results at $951C.
- Map: bank 7 $EE92 `$F6` = 6.
- Colour editor: bank 7 $F1AB, list $F220 = `01 02 10 20`, editor $FA60. With `$2B` = `$2C` and `$27` = $E0, leaving it with Down held raises values and money to the maximum.

Seen in MesenCE (26 December 2026): the menu "Hyper Debuggers Mode" opened, stage 02 was set and the game began at STAGE 2.
