# Power Blade 2 (U)

Power Blade 2 (USA).nes

- MD5: 9ce72ac36a79aa76bf5634f568a6a4d7
- SHA1: d94b0457397eeaf75c6b4a1ec7e08f7270f614b4
- SHA256: 731dc63066b905ac6dd0ebb10a6cb63e63069ee22bd8a7510831d8f6c5cb0a1c

## Secrets

### Sound test

1. On the title screen hold **A + B + Left** on **controller 2**.
2. Press **Start** on controller 1. The screen SOUND MODE opens.
3. **Up** and **Down** choose, **A** plays, **B** stops.
4. Press **Reset** to leave. There is no other way out.

Confirmed: tried in the emulator.

It is the same as in [Power Blade](power-blade.md).

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E9C7, RESET $E5B9, IRQ $E640.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: $EBB0, reads both pads twice and needs both reads to agree. New presses
`$48` / `$49`, held `$4A` / `$4B`. A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test

Same as [Power Blade](power-blade.md): on the title screen, **hold A + B + Left on controller 2 and press
Start on controller 1**.

```
EDE3  lda $48 / and #$10 / beq no    ; Start, pad 1
EDE9  lda $4B / and #$80 / beq normal ; pad 2: A held
EDEF  lda $4B / and #$40 / beq normal ; pad 2: B held
EDF5  lda $4B / and #$02 / bne $EE09  ; pad 2: Left held
EE0C  lda #$08 / jsr $EEBA            ; game state 8 = $8B8A (bank 0)
```

In the sound test, Up and Down choose, A plays and B stops.

Seen in MesenCE: the screen is headed SOUND MODE and begins with PROLOGUE and STAGE1. Start and Select do not leave it, so Reset is needed.

### Other checks

| Where | What |
|---|---|
| $EDCA | title: Select moves between the two lines |
| $D0C1 | Start pauses |
| $D269 | while paused, Up and Down choose the suit |
| $EE5D | Select uses a tank |
| $987A (bank 0) | password: 12 symbols |
| $9A03 (bank 0) | password check: calculated tests only, no special passwords |

### Reset

RAM is cleared. No Reset counter.
