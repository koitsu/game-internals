# Power Blade (U)

Power Blade (USA).nes

- MD5: b075387812a32bfc66afd9c54422fdff
- SHA1: 97f10a427ddc3d5828ad621ca1d5f46a2ac3ec5a
- SHA256: 11b480e0a7f46026f603d90bf089c8f3ab3321b2635aaee616dc7c4d0a9a6e79

## Secrets

### Sound test

1. On the title screen hold **A + B + Left** on **controller 2**.
2. Press **Start** on controller 1. The screen SOUND MODE opens.
3. **Up** and **Down** choose, **A** plays, **B** stops.
4. Press **Reset** to leave. There is no other way out.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F35A, RESET $F186, IRQ $F20A.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: $F4AD, reads both pads twice and needs both reads to agree. New presses `$48` / `$49`, held `$4A` /
`$4B`. A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test

On the title screen, **hold A + B + Left on controller 2 and press Start on controller 1**.

```
F63C  lda $48 / and #$10 / beq no    ; Start, pad 1
F642  lda $4B / and #$80 / beq normal ; pad 2: A held
F648  lda $4B / and #$40 / beq normal ; pad 2: B held
F64E  lda $4B / and #$02 / bne $F65D  ; pad 2: Left held
F65D  lda #$06 / sta $18              ; game state 6 = $84D5 (bank 0)
```

In the sound test, Up and Down choose, A plays and B stops. There are 51 entries (0-50).

Seen in MesenCE: the screen is headed SOUND MODE and begins with PROLOGUE and STAGE1. Start and Select do not leave it, so Reset is needed.

### Other checks

| Where | What |
|---|---|
| $F623 | title: Up and Down move between the two lines |
| $D176 | Start pauses |
| $D290 | while paused, Up and Down choose which kind of tank to use |
| $F73C | Select uses the chosen tank |
| $9478 (bank 0) | password: 8 characters |
| $9677 (bank 0) | password check: checksum and range tests only, no special words |

### Reset

RAM is cleared, except page 1. No Reset counter.
