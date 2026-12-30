# Megaman (U)

Mega Man (USA).nes

- MD5: 8cfaa33b1ec522ce89ab82af2dd17da7
- SHA1: 51a9fe7b5cb82833fc416e0f29b965495d9ce49a
- SHA256: 6f74e8a7575ab43a36ea4cb337114ca1af8b1955b7e8ee4a6088a3824e736e34

## Secrets

### Pause without the weapon menu

1. During play press **Select**.
2. The game pauses, and the shots stay on the screen.

Confirmed: tried in the emulator.

No secret button code that works was found. A test function for controller 2 is left in the game, but it is switched off.

## Technical details

Mapper 2, 8x16K PRG, CHR RAM. NMI $D4A8, RESET $C008, IRQ $C008.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: $D58D. `$14` / `$15` controllers 1 and 2 held, `$18` / `$19` new.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no working secret codes found

There is a disabled test feature for controller 2.

### Leftover: controller 2 in mid-air

While Megaman is falling, bank 5 $95A2 reads controller 2 and then does `and #$00`, so the answer is always "nothing pressed". Any other
number there would let a button on controller 2 stop him from falling. It looks like a test aid that was switched off this way.

### Worth knowing: Select pauses too

Select pauses the game without opening the weapon menu ($91CF). Unlike the menu, it leaves shots on the screen and stops only the counters `$47`,
`$94` and `$95` while it lasts.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| $FA10, $FA40 | Start, Select | title, continue or stage select after game over |
| bank 6 $B27C, $B724 | D-pad, Start, A, B | stage select and weapon menu |
| bank 5 $9165 to $A629 | all | play |
| bank 6 $AD53 | Start | leave the ending |

### Reset

RAM is cleared, except that the high score is rebuilt from fixed values. No button is read.

Seen in MesenCE (26 December 2026): the game pauses and a shot stays where it is.
