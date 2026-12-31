# Freedom Force (U)

Freedom Force (USA).nes

- MD5: 021588483ce9007c5e4175aecae760e4
- SHA1: 72a9c4280f6fb9b934cada8ee1b622a5027e2ea0
- SHA256: a9a2a98226380a291f86dd988f9b34c36e588b3e21dbf01d45f4de0eef53a444

## Secrets

### Sound test

You need controllers in both sockets. The light gun is not needed for this.

1. On the title screen press **Start** on controller 1. The screen AIM AND FIRE TO SELECT GAME appears.
2. On controller 2, hold **A + B + Up + Left** (exactly these four).

In the sound test use controller 2: **Up** and **Down** change the number, **A** plays it, **B** stops it. Pressing **A + B** at the same moment restarts the game.

Confirmed: tried in the emulator.

### Choose the game without the light gun

On the screen AIM AND FIRE TO SELECT GAME, hold these buttons on controller 1:

- **Start + Left**: 1 player.
- **Start + Right**: 2 players.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F08B, RESET $FFF3, IRQ $FFF3.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Tests in MesenCE are noted below.

Pad routine: the controllers are read at bank 0 $80B5, bank 1 $836D. Buttons in `$ED`, `$F5`, `$F6`, `$06FC`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Correction: button bits and variables

The controllers are read at bank 7 $C035 with `rol`, so the bits are A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01. `$F5`/`$F6` are the new presses of controllers 1 and 2, `$F7`/`$F8` the held buttons.

### Secret: sound test

The loop of the select screen is at bank 7 $E5D5. $E5F3: `lda $F8; cmp #$CA; bne; jmp $F009` ($CA = A, B, Up, Left on controller 2). $F009 is the sound test; it prints string $10 of bank 2 (SOUND TEST). `$E0` is the number. Up/Down are bits 08/04 of `$F6`, A writes `$06FD`/`$06FC`, B stops, and `$F6` = $C0 jumps to the restart at $E39B.

### Secret: choice without the light gun

$E5DE: `lda $F7; cmp #$12` (Start + Left) sets `$DE` = $64, `cmp #$11` (Start + Right) sets `$DE` = $65. These are the values that a shot at the two targets gives. $E613 turns them into one player (`$C0` = 0) or two (`$C0` = $80).

### Small thing: credits earlier

Before the first title screen, $E4C7 tests `$F8` for A (controller 2). If it is held, the pages with the credits and the high scores ($CBE9) are shown at once. Otherwise they come only in the later rounds of the opening.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET, SOUND TEST. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

Seen in MesenCE (26 December 2026): The emulator puts a light gun into the socket of controller 2, so the buttons could not be pressed there. With their value ($CA) written to `$F8` on the select screen SOUND TEST 00 opened.

Seen in MesenCE (26 December 2026): Start + Left on the select screen set `$DE` = $64 and began a game for one player (HIJACK IN PROGRESS, GOOD LUCK RAD REX). Start + Right was not tried.

Seen in MesenCE (26 December 2026): with an ordinary controller in socket 2 (the automatic light gun of the emulator switched off): A + B + Up + Left held on the select screen opened SOUND TEST 00, and Up twice made it 02.
