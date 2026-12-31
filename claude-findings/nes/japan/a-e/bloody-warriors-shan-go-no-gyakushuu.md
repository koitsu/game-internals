# Bloody Warriors - Shan-Go no Gyakushuu (J)

Bloody Warriors - Shan-Go no Gyakushuu (Japan).nes

- MD5: 1f572ac47fb1ce4bcab100b341cc5e72
- SHA1: 186b86c0004e43e707f00248dce1a9a2f9818702
- SHA256: 71f9ab0bd73e747b4398b9d707673568f0a2643be2ff4c832423aa6da9840a85

## Secrets

### Test buttons that no longer work

The makers left their test buttons for **controller 2** in the game: walking through walls, ending a fight at once, a page with the enemies in battle and pages with other pictures. But the finished game **never reads controller 2**, so no button can use them.

Tried in the emulator: A on controller 2 did nothing. When its button was put into memory by hand, the test pages appeared.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C000, RESET $FF5C, IRQ $FF5C.

Status: **from code; checked in MesenCE: the test buttons are there, but controller 2 is never read.**

Buttons: `$3A`/`$3C` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- The NMI calls only $C1F1 ($C18D), which reads controller 1 into `$3A` / `$3B`. The entry for controller 2, $C1FF (`ldx #$01`), is called from nowhere, and nothing else writes `$3C`; it stays 0.
- What the leftover tests would do:

- Walking: bank 10 $80A9 `lda $3C; bmi`, also $89C5.
- Fight: bank 15 $E008, then $E3E7.
- Start: bank 15 $C73E; screens $C9F5, $C99D, $C9C9; Down ($C75E) sets `$69B6` = $FF.
- Any new press on controller 2 also leaves the routines at bank 14 $9F51 and $A305; which screens these are was not followed.

### Emulator notes (December 2026)

A held on controller 2 before and during Start on the title: `$3C` = 00 at $C73E, normal menu. With `$3C` kept at 80, 40 or 08 by hand at that moment: a battle picture with an enemy, a cave scene with a large enemy and a text, and an almost black page.
