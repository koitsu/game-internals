# Tecmo Super Bowl (J)

Tecmo Super Bowl (Japan).nes

- MD5: 2da6b1b96720e7531daee0b35987e7f4
- SHA1: 356b7088def751db95c215ae84b382da45d053f1
- SHA256: 69cb9f5b35088fd1b2b2e9d9d37fc391c9e840412978fd7347c5d03da6ddeda0

## Secrets

### Sound test

1. On the title screen hold **B** and **Left** together, and no other button. SOUND MODE opens.
2. **Up** and **Down** change the number, **A** plays, **B** stops, **Start** goes back.

Confirmed: tried in the emulator.

### Freeze and slow motion

1. On the very first screen after you switch on (TECMO PRESENTS), wait until the picture is there and then press **Down** exactly 7 times.
2. Then press **A, B, Select** or **Start** to go on.
3. From now on you can hold **Select and A** to freeze the game and **Select and B** for slow motion, at any time.

Confirmed: tried in the emulator. The [American version](../../usa/p-t/tecmo-super-bowl.md) has the same secrets.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C130, RESET $FFF0, IRQ $C2C2.

Status: **read in the code and tried in MesenCE.** The button tests were read one by one in the American version; here the secrets and the finds of the script were read.

Pad routine: the controllers are read at bank 15 $C255. Held buttons in `$35` and `$36`, new ones in `$38` and `$39` (controllers 1 and 2), both together in `$37` and `$3A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 15 $C0C0: "AKIHIKO"

### Secrets: sound mode, freeze and slow motion

Held buttons are in `$35`, new presses in `$38`.

- Title, bank 8 $8057: `lda 35; cmp #42` (B+Left): sound mode, bank 13 $802D (`$E1` = 0 to $3B; text $6F of bank 3).
- First screen, bank 8 $8034: `$06F6` counts Down.
- Bank 15 $C2A3: only if `$06F6` = 7: Select+A held stops the game, Select+B held lets only one of eight frames run.

To test: watch `$06F6` = 7.

Seen in MesenCE (26 December 2026): SOUND MODE opened with B + Left on the title.

Seen in MesenCE (26 December 2026): `$06F6` = 7 after seven presses on TECMO PRESENTS (from frame 60). At the coin toss Select + A held for 3 seconds stopped the game; without the code it went on in the same time. Slow motion: see below.

Seen in MesenCE (31 December 2026): slow motion. Down 7 times, then on the title Select + B held for 4 seconds: of 246 frames 212 were skipped ($C2BC) and 34 were played ($C2BF), about one in eight.
