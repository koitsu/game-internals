# Qix (U)

QIX (USA).nes

- MD5: 13aa8f5c403ef1d3dfd25ad348dc3f31
- SHA1: 924e3d57dbb145f366b062faa27c27824f792e8a
- SHA256: 10806ddfecfa7529eec58885345a6c5f77b0b3bab0e7467fec98887d5872a794

## Secrets

No secret button code that works was found.

An extra life with Select is left over from the developers, but it is switched off. It worked in the emulator only after the game's memory was changed.

## Technical details

Mapper 1, 8x16K PRG, CHR RAM. NMI $8003, RESET $FF90, IRQ $8039.

Status: **from code; the switched-off extra life was run in MesenCE.**

Pad routine: bank 0 $83A0. Controller 1 in $36, controller 2 in $37, held buttons only.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no working secret codes

### Leftover: Select gives an extra life (switched off)

During play, Select calls $BBE7 every time it is seen held:

```
BBE7 lda $8006     ; a constant in the ROM, it is 00
BBEA beq $BBF7     ; 00 = do nothing
BBEC lda $64       ; lives
BBEE cmp #$04
BBF0 bcs $BBF7
BBF2 inc $64       ; one more life, up to 4
BBF4 jsr $98A1     ; draw the lives
```

$8006 lies in ROM and holds 00, so this never runs. With any other value in that byte (iNES file offset 0x16), Select would give lives up to 4.

Seen in MesenCE with that byte changed to 1 in the emulator's memory: Select raises the lives from 3 to 4 and no further. With the original byte
Select does nothing.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| $8C8E | Start | Leaves the high-score screen |
| $A0B2 | Start, Up, Down, Select | Title menu |
| $A205 | Start | Ends the demo |
| $B3FE to $B49C | A, B, directions | Slow and fast draw, moving |
| $9E69 | A, B, Start | Ends the pause |

### Reset

No warm-boot check on the buttons or on RAM that changes anything in the game.
