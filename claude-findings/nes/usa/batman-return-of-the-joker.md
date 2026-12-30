# Batman - Return of the Joker (U)

Batman - Return of the Joker (USA).nes

- MD5: 204ae46bcfccd1bfecb46db7c5aa0f6d
- SHA1: 81ae6a89d59dac003871e1f2560c26dfb7b369c1
- SHA256: 266bcbd902fb4a23ae4fa44099cb5de8cfdbc367b36a933fc2c88a7628dd7990

## Secrets

### Sound test

1. On the title menu choose NEW GAME.
2. Hold **A + Start**, and nothing else, until the screen changes. A quick press is not enough.
3. In the SOUND TEST:
   - **Up** and **Down**: choose the line (BGM, EFFECT, EXIT)
   - **Left** and **Right**: change the number
   - **A**: play, or leave on the line EXIT
   - **B**: stop

Confirmed: tried in the emulator.

### A password the game never shows

1. On the password screen enter **NXRD**.
2. You start at the same place as with GPZT, the last normal password.

Confirmed: tried in the emulator.

### All passwords

In the order of the game: **LPRZ, MDRR, NMLL, NWKL, LGZQ, GPTW, GNXF, KHCN, QGVN, WBZT, FFHG, CKQG, GPZT**. No password gives you lives or weapons.

Confirmed: tried in the emulator. All 13 were tried.

## Technical details

Mapper 69 (FME-7), PRG 8x16K, CHR 32x8K. NMI $E1D0, RESET $E2E6, IRQ $E2A9.

Status: **from code; NXRD and the sound test were run in MesenCE.**

Pad routine $C1DB-$C21B: pad 1 only. New `$F5`, held `$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The title and password code is stored in **CHR ROM** (1K banks $F0-$F7) and copied to RAM $6000 by
bank 1 $98C3, so a disassembly of PRG alone does not show it. Copy: `work/batjoker_ram/bank0.bin`.

### Secret 1: sound test

**On the title menu choose START, then hold A+Start (nothing else) until the screen changes.**

- Menu loop $61BF: Left = START, Right = PASSWORD, Select = toggle; new A, B or Start confirms.
- The chosen word then flashes, the screen fades, and the routine returns to $D3C6:

```
D3C6  lda $F6      ; held buttons
D3C8  cmp #$90     ; exactly A+Start
D3CA  bne $D3D8    ; no: start the game
D3CC  lda #$1C     ; yes: map the sound test
D3D5  jmp $9A36
```

The check comes *after* the flash and fade, so a quick tap is not enough: the buttons must still be down.
The same check runs after a correct password, so holding A+Start there works too.

Sound test (bank 6 $9A36-$9B38):

| Button | Action |
|---|---|
| Up / Down | choose row: music, effects, exit |
| Left / Right | change the number (13 tunes, 26 effects) |
| A | play; on the exit row, go to the reset routine |
| B | stop |

Seen in MesenCE: the menu shows SOUND TEST with BGM, EFFECT and EXIT. The word on the title menu is NEW GAME, not START.

### Secret 2: a password the game never shows

Password check $6532-$659F compares four letters with a table of **14** entries at $6E6C.
The game's own list (bank 4 $9E61, pause screen) has only 13. The extra one is **NXRD**.
$65A3 turns entry 13 into entry 12, so NXRD starts at the same place as GPZT, the last password.
Seen in MesenCE: NXRD is accepted, `$0400` becomes $20 and play begins.

| Password | Start stage `$0400` | Password | Start stage `$0400` |
|---|---|---|---|
| LPRZ | 00 | KHCN | 12 |
| MDRR | 02 | QGVN | 16 |
| NMLL | 06 | WBZT | 18 |
| NWKL | 08 | FFHG | 1A |
| LGZQ | 0A | CKQG | 1C |
| GPTW | 0C | GPZT | 20 |
| GNXF | 10 | **NXRD** | 20 |

Stage values are the game's internal numbers (table $D94E). No password gives lives, weapons or other bonuses.

### Other checks

| Address | Check | Use |
|---|---|---|
| $7E60 (RAM) | A, B, Start | skips the title intro |
| $63A4 (RAM) | Select | password screen: back to the title through reset |
| $D46C / bank 4 $9C88 | Start | pause on / off |
| bank 1 $9065, $90EA, $93BC, $9A5F, $9ABD, $9B2C | A, B, Start | skips story scenes |
| bank 2 $85xx-$93xx, bank 5 $BD81 | A, B, directions | play |

### Reset

$E2E6 clears zero page and RAM pages 2-7 ($C117). No warm-boot signature; Reset has no hidden effect.

Seen in MesenCE (26 December 2026): all 13 passwords were typed. Each sets `$0400` to the value in the table above. For 12 of them play had begun when the picture was taken; for CKQG it was the card STAGE 6-2. The made-up word LPRY is not accepted; the password screen stays.
