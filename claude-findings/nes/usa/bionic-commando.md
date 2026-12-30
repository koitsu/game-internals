# Bionic Commando (U)

Bionic Commando (USA).nes

- MD5: 2d5d6b062716385da2ab59c2a005c29d
- SHA1: d3a4bfd995d18c4a386971631759aeca3a7cff8d
- SHA256: ade9a70b5cdb94ff24e2f37a0327262e5f94037580256dc36c483fae729f31f2

## Secrets

### Leave an area

1. In an area with the side view hold **A + B + Start** on controller 1.
2. The screen gets dark and you return to the map. It should not cost a life.

It does not work in a few areas. Perhaps the manual explains it, so it may not be a secret.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, PRG 16x16K, CHR RAM. NMI $C058, RESET $FFE0 (-> $C000), IRQ $C0B2. Last bank fixed at $C000.

Status: **from code; the command was run in MesenCE.**

Pad routine $C184: new `$F8`/`$F9`, held `$FA`/`$FB` (pad 1 / pad 2; standard + expansion bit).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden command: leave an area

**In a side-view area, hold A+B+Start on controller 1.** The screen fades out and you return to the map.

```
CC76  lda $CC / cmp #$03       ; in an area
CC7C  lda $065A / cmp #$11     ; not in player state $11
CC8F  lda $0779 / bmi no       ; energy not below 0 (not dead)
CC94  lda $FA / and #$D0 / cmp #$D0   ; A, B and Start held (others ignored)
CC9C  lda $34 / bne no         ; not in area numbers $13-$15
CCA2  lda #$04 / sta $CD       ; leave
```

State 4 ($CA75) fades the screen, then sets `$CC`=1 ($CA98), which is the map ($CA5D -> bank 13 $A401).
No life is taken in this code. It does not work in areas `$4C` = $13-$15, which use a separate play routine ($CC1B).

Seen in MesenCE: in area 1 the three buttons lead back to the map.

This is the only button combination in the game. It may be described in the manual; the code cannot tell us that.

### Other checks

| Address | Check | Use |
|---|---|---|
| $CC83 | Select | in an area: opens the state 3 screen (bank 13 $AAD6) |
| $C7DC, $C873 | Start | title: skip the scroll, start |
| $C800 | Select | title: new game / continue (`$73`), only after continues exist (`$04F9`/`$04FA`) |
| $CC63 | Start | ends the demo |
| $C4D9, $C4EB, bank 11 $B0F5 | Left, Right, A | selection screens |
| bank 13 $8095-$BF41, bank 14 $971B-$BB5C | single buttons | map and play |

Controller 2 is read, but no code uses its values. No sequences or press counters were found.

### Reset

$C000 clears RAM. There is no warm-boot signature, so pressing Reset has no hidden effect.
