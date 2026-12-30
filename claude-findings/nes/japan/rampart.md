# Rampart (J)

Rampart (Japan) (Konami).nes

- MD5: cf4fb266fdd780f3b52b1bac885b93af
- SHA1: 39172294aba255ebc8ec5113064d9115916e41df
- SHA256: 690561308f11f4e444dbd5954078fa34f1087185cdb607c80677a77936ceeb67

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

The Konami code on controller 2 is left over in the game, but it does nothing.

### Go back to the title

1. At any time hold **Select** and press **Start**. Your settings are kept.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, CHR RAM. NMI $EB50, RESET $EA94, IRQ $EBC6.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: bank 7 $C5C2. Held $F4/$F5 (controller 1/2), new presses $F6/$F7.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no working secret codes

### Leftover: a Konami code that does nothing

At bank 4 $96CD there is a check for **Up, Up, Down, Down, Left, Right, Left, Right, B, A on controller 2**. The list is at $96EC (`08 08 04 04 02 01 02 01 40 80`), $6C counts how far you got, and $C9 becomes 1 when all ten are right.

It has no effect:

- Nothing calls $96CD. The address does not occur anywhere as a jump, a call or in a table, and the code before it ends with `rts`.
- Nothing reads $C9 afterwards.

So both the call and whatever it switched on were taken out before the game was sold.

### Not a secret, but good to know

Hold **Select** and press **Start** at any time to go back to the title ($C00A jumps to the reset code). Settings are kept.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| Bank 7 $C06B | Up, Down, Select, A, Start | Title menu |
| Bank 5 $9E32 to $A59B, bank 7 $D823 to $D92A | all | Options |
| Bank 7 $CFD8 | Start | Pause |
| Bank 4 $884D to $8947 | directions, B | Moving the cursor, B is faster |

### Reset

$EA94 looks at $05FE/$05FF ($D9). If they match, the settings in $05E0-$05FF are kept. No secret there.

Seen in MesenCE (26 December 2026): Select + Start leads back to the title.
