# Dr. Mario (JU) (PRG1)

Dr. Mario (Japan, USA) (En) (Rev 1).nes

- MD5: a4e02baf4284348c045655b91cb84bde
- SHA1: 0f18c2a5760be0647339b0e3cab9183af86fdd8c
- SHA256: 5f4849329f0ece227a3c7d6a63c0ecb6c9a1edee424e70e7bc6fa4bfda4a82d8

Dr. Mario (Japan, USA) (En).nes

- MD5: b1ec5af2d666bfdda49328793e05fe47
- SHA1: d51bf5cabd06ffac94d3b72e6d9bbc0f014ecc9c
- SHA256: db97089822667cb5befe91ebc9e5c72be04383d60e6dbca9531ef2ba62187382

## Secrets

### Go back to the title

1. During play or in the pause, hold **A + B + Select + Start** on controller 1.
2. The game goes back to the title screen.

It is the same in both versions of the game.

Confirmed: tried in the emulator.

### Keep your high scores

Pressing **Reset** keeps the high scores and the menu settings. Switching the power off loses them.

Confirmed in the emulator, with test scores that were set by hand.

### Other secrets

No other secret button code was found in the parts of the code that check the buttons.

## Technical details

Mapper 1 (MMC1), 2x16K PRG, 4x8K CHR. NMI $8005, RESET $FF00, IRQ $803A.

Status: **from code; tests in MesenCE are noted below.**

### Controller reading

$B7AD/$B7E1 (called from NMI at $9149). New presses: pad 1 $F5, pad 2 $F6. Held: $F7, $F8.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

The only multi-button input is a reset shortcut:

- **A + B + Select + Start held on controller 1** during play or while paused goes back to the title
  ($97A3 and $97EB test for exactly $F0).

### Other checks

| Where | What |
|---|---|
| $98A4 | Title: Up, Down, Select change 1P/2P; Start confirms |
| $99F9 | Setup screen: B goes back, Start begins, Up/Down choose the line |
| $9ADF, $9B37, $9A51 | Virus level (stops at 20), speed, music |
| $97B7 | Pause |
| $9157 | Start ends the demo |

Leftover: $91A0 records controller 1 instead of playing a demo when $0741 = $FF. Nothing sets that
value, and the target address is in ROM, so it does nothing in this cartridge.

### Reset

$807E compares a 10-byte signature at $0710 with $A008. If it matches, the high scores
and menu settings survive Reset. No counter, no secret.

### Version: PRG0

Same result: all 44 uses of the button variables are the same. Code moved and other parts changed.

Seen in MesenCE (26 December 2026): the four buttons lead back to the title, both in play and in the pause.

Seen in MesenCE (26 December 2026): test values written by hand at `$0700`-`$0702` were still there after Reset.
