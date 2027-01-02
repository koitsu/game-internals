# Ninja Gaiden III - The Ancient Ship of Doom (U)

Ninja Gaiden III - The Ancient Ship of Doom (USA).nes

- MD5: 2a2cd39d331c85ac26f35334e6721971
- SHA1: 13641795d5cecaf433dbcd614a77ebbda1028525
- SHA256: c04c5c03653d1611ba9164ce5276748347f5fd3baeb867101b2a06b9b249a9b4

## Secrets

### 99 continues

1. Switch on and press nothing. The opening and the title screen take turns.
2. Wait until the title screen appears for the **eighth time**.
3. Hold **A + B + Select + Up + Left**, and nothing else, and press **Start**.

You have 99 continues instead of 5. If you miss the eighth time, press Reset and begin again.

Confirmed: tried in the emulator. (Instead of waiting, the number of title screens was set there by hand.)

### Leftover

A stage select and sound test of the developers is still in the game, but it is switched off, and no button can turn it on.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C68F, RESET $FFE0, IRQ $C7B0.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: $C675, called in the NMI at $C784. `$12` held, `$13` new. Controller 2 is not read.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: 99 continues

1. Switch on and press nothing. The opening and the title screen take turns.
2. Wait until the title screen appears for the **eighth time**.
3. Hold **A + B + Select + Up + Left** and press **Start**. Nothing else may be held.

You begin with **99 continues** instead of 5. If you miss the eighth time, press Reset and start again.

How it works: `$ED` counts the title screens. At $AA45 the held buttons must be $FA and `$ED` must be 8. Then `$EE` and `$EF`, the two digits of the number of continues, are both set to 9.
Each continue takes one off at $CBA7.

Seen in MesenCE: with the code `$EE` and `$EF` are 9 and 9, normally 5 and 0. I set the title counter `$ED` to 8 by hand instead of waiting for the eighth title screen.

### Leftover: test functions switched off by one byte

The byte at $FFF9 ($70) switches test functions. Bit 6 is set in this ROM, which turns two of them **off**:

- **Stage select and sound test** at power-on ($AB29). A + Right and A + Left change the right digit, B + Right and B + Left the left digit, Select plays the number as a sound, Start begins at that stage.
- **Select during pause** ($CD44) switches a flag, `$9C`. Nothing that reads the flag was found.

Bit 7 would leave out the opening scene. No button changes this byte, so these are out of reach.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| bank 2 $AA22 | Start | begin |
| bank 2 $94C9, $95B6 | Start | go on, continue after game over |
| $CD22, $CD4F | Start | pause |
| bank 2 $9AAC to $9D49, $A7FB, $A8A2 | D-pad, A, B | play |

### Reset

No button is read there. RAM is cleared.

### The Japanese game

[Ninja Ryuuken Den III](../../japan/k-o/ninja-ryuuken-den-iii-yomi-no-hakobune.md) does not have the code for 99 continues. Its title tests only Select, Up, Down and Start. The switched-off stage select and sound test are in both versions.
