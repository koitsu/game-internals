# Shinobi (Tengen)

Shinobi (USA) (Unl).nes

- MD5: 4cd160b79dc9204c7fc8168e6175b47f
- SHA1: 515c0c8db50ae6361087dbebbf8fa17df7434506
- SHA256: 24e1e425b84776ab2116b4dd1a85545f78e9a507caa8367a490cc77adab46874

## Secrets

### Stage select

1. On the title screen press **Down, Down, Left, Right, Up, Up** on controller 1. These must be the first six buttons you press there.
2. Press **Start**.
3. **A** goes to the next stage and **B** to the one before, from 1-1 to 5-4.
4. Press **Start** to begin.

After a mistake wait until the title screen comes again.

Confirmed: tried in the emulator.

## Technical details

Mapper 64, 8x16K PRG, 16x8K CHR. NMI $E154, RESET $E000, IRQ $E004.
Status: **from code; the title screen code was run in MesenCE.**

Pad routine: bank 7 $E1D1. Held buttons in $31/$32, new presses in $3A (controller 1 only).
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: stage select

On the title screen press on controller 1:

**Down, Down, Left, Right, Up, Up**, then **Start**

The title loop ($A914, bank 4) records the first six presses in $074B-$0750. When Start is pressed they are compared with 20 20 40 80 10 10 ($A96D). If they match, $074A = 1 and $909B opens the stage select at $9295.

The code must be the **first** six presses on the title; there is no second try until the title comes round again.

On the stage select, **A** goes to the next stage, **B** to the previous one, and **Start** begins. There are 19 stages: 1-1 to 1-3, then 2-1 to 5-4.

Select also leaves the screen, after setting $39 = 2. Nothing found reads $39, so it has no known effect.

Seen in MesenCE: three presses of A change 1-1 to 2-1, and the game begins there.

### Other checks

| Where | What |
|---|---|
| Bank 0 $9553 | Select changes the item on the pause screen |
| Bank 0 $9AAC | Start pauses |
| Bank 6 $BA7D | Any button leaves a text screen |

### Reset

No reset counter and no reset trick found.
