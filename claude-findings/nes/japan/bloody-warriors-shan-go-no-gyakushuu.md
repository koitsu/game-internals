# Bloody Warriors - Shan-Go no Gyakushuu (J)

Bloody Warriors - Shan-Go no Gyakushuu (Japan).nes

- MD5: 1f572ac47fb1ce4bcab100b341cc5e72
- SHA1: 186b86c0004e43e707f00248dce1a9a2f9818702
- SHA256: 71f9ab0bd73e747b4398b9d707673568f0a2643be2ff4c832423aa6da9840a85

## Secrets

The makers left their test buttons in the game. All of them are on **controller 2**.

### Walk through walls

Hold **A** on controller 2 while you walk. Nothing stops you, and no enemies attack.

Not tried yet: this comes from reading the game's code.

### End a fight

Press any button on controller 2 in a fight. The fight is over at once. Whether you get the reward is not known.

Not tried yet: this comes from reading the game's code.

### More test buttons at the start

Just after the console is switched on, **A**, **B** or **Up** on controller 2 each open a test screen; only Reset leaves it. **Down** switches walls and enemies off for the whole game. The exact moment is not known.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C000, RESET $FF5C, IRQ $FF5C.

Status: **from code.** Nothing was run.

Buttons: `$3A`/`$3C` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Walking: bank 10 $80A9 `lda $3C; bmi`, also $89C5.
- Fight: bank 15 $E008, then $E3E7.
- Start: bank 15 $C73E; screens $C9F5, $C99D, $C9C9; Down ($C75E) sets `$69B6` = $FF.
- Any new press on controller 2 also leaves the routines at bank 14 $9F51 and $A305; which screens these are was not followed.
