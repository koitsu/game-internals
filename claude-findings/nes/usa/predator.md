# Predator (U)

Predator (USA).nes

- MD5: a0632483bb8d65e25d87f6e1303b3876
- SHA1: 3a297b593053d6571db576d4c626ce9cc686ff27
- SHA256: f8f7493465791fe222006eac34c3a9bc997270b896acfa8f4236f838b9d7c3a5

## Secrets

### Give up a life

Useful only when you are stuck.

1. Press **Start** to pause.
2. Press **A** or **B**. You lose a life.

Confirmed: tried in the emulator.

### Skip a normal stage

For this and the next secret you must hold opposite directions at the same time. A normal NES controller is made to prevent that. A worn controller, or one with separate direction buttons, can do it.

1. During a normal stage hold **Left + Right**.
2. Also press **A** for the stage's first exit, or **B** for its second exit. Not both.

Confirmed: tried in the emulator.

### Skip a "big mode" stage

1. Hold exactly **Up + Down + A** before the screen that comes before the stage ends.
2. Keep holding until the stage would start. It counts as won, and the next normal stage begins.

Confirmed: tried in the emulator. (The game was made to begin at BIG MODE 1 there by hand.)

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C643, RESET $C000, IRQ $FEFE.

Status: **from code; giving up a life and both stage skips were run in MesenCE.**

Pad routine: $F443. Pad 1 held `$8D`, new `$8F`; pad 2 held `$8E`, new `$90`.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Both skips below need opposite directions held at once. A normal NES D-pad is made to prevent that, so they
were probably meant for the makers' own test controllers. A worn pad, or one with separate direction buttons,
can do it.

### Secret: skip a normal stage

During a normal stage, hold **Left + Right** and

- **A**: leave through the stage's first exit;
- **B**: leave through its second exit.

A and B together do nothing.

Seen in MesenCE: in stage 1 both choices lead to STAGE 2, and no life is lost.

```
C35E  lda $8D / and #$C0 / cmp #$C0 / bne normal  ; Left and Right
C366  lda $8D / and #$03                          ; A and B
C36A  sec / sbc #$01 / and #$03                   ; A -> 0, B -> 1
C36F  cmp #$03 / beq normal                       ; neither
C373  cmp #$02 / beq normal                       ; both
C380  jsr $E298                                   ; take exit 0 or 1
```

### Secret: skip a "big mode" stage

Hold exactly **Up + Down + A** while the screen before the stage ends. The stage counts as won. The pad is
read once there ($C418), so the buttons must already be down.

```
C418  jsr $F443
C41B  lda $8D / cmp #$31 / bne play    ; Up + Down + A and nothing else
C421  lda #$80 / sta $0505             ; "won"
```

Seen in MesenCE, with a new game made to begin at BIG MODE 1 by a change in memory: with the three buttons held the next normal stage starts, still
with 4 lives. Without them BIG MODE 1 waits on its opening screen.

### Give up a life

Press Start to pause, then **A or B**: the health bar is emptied and you lose a life ($C596-$C5BD). Useful
when stuck. Start continues as normal.

Seen in MesenCE: A empties the health bar, and 4 lives become 3.

### Other checks

| Where | What |
|---|---|
| $E0C3 | Up at a doorway goes through it |
| $887A (bank 6) | B uses the weapon |
| $8169 (bank 6) | A jumps; holding it jumps higher |

The game has no passwords.

### Reset

RAM is cleared. No Reset counter.
