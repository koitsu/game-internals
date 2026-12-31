# Tecmo Super Bowl (U)

Tecmo Super Bowl (USA).nes

- MD5: 4cc52d2b8db32fb8d167356e129d9861
- SHA1: 0f0284970cffc719c9993a9303e72077c0f8513a
- SHA256: ddb5fb280e0887bf57744ac76bae60d44ce6b7ce381b18a183a751bbeca84036

## Secrets

### Sound test

1. On the title screen hold **B** and **Left** together, and no other button. SOUND MODE opens.
2. **Up** and **Down** change the number, **A** plays, **B** stops, **Start** goes back.

Confirmed: tried in the emulator.

### Freeze and slow motion

1. On the very first screen after you switch on (TECMO PRESENTS), wait until the picture is there and then press **Down** exactly 7 times.
2. Then press **A, B, Select** or **Start** to go on.
3. From now on you can hold **Select and A** to freeze the game and **Select and B** for slow motion, at any time.

Confirmed: tried in the emulator. The [Japanese version](../../japan/p-t/tecmo-super-bowl.md) has the same secrets.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C130, RESET $FFF0, IRQ $C2C2.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 13 $9B42. Buttons in `$88`, `$45`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 8 $8E54: `lda 66D0,x; cmp 45; bne 8E62; lda 66D1,x; cmp 44; beq 8E69; inx; inx`

### Words in the program

These words were found as text: SOUND MODE. They can be part of an ordinary menu; no button code that leads to them was found.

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

Seen in MesenCE (26 December 2026): `$06F6` = 7 after seven presses on TECMO PRESENTS (from frame 60). At the coin toss Select + A held for 3 seconds stopped the game; without the code it went on in the same time. Slow motion was not tried.
