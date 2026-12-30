# Battletoads (U)

Battletoads (USA).nes

- MD5: 1008f948966f7acc626bb5bf70c5089a
- SHA1: b5e4af9df63361498ed54a4e71bfe01e8d1a1481
- SHA256: 2cc2a9afae9b9e875f0fd2f36affb615d81ce4301dbf530336fc23add999e63d

## Secrets

### 5 lives instead of 3

1. On the title screen hold **Down + A + B**, and nothing else.
2. Press **Start** while you hold them. A different sound tells you that it worked.

Both players can do this on their own controller. It also works on the screen PRESS START TO CONTINUE, so you get 5 lives with every continue.

Confirmed: tried in the emulator.

## Technical details

Mapper 7, PRG 16x16K (8 banks of 32K; `work/battletoads` bank pairs 0/1, 2/3 ... at $8000/$C000), CHR RAM.
Start-up code: bank 0 $82AB.

Status: **from code; the title screen code and the continue were run in MesenCE.**

Pad routine $8D78: held `$29`/`$2A`, new `$2B`/`$2C` (pad 1 / pad 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: 5 lives instead of 3

**Hold Down+A+B, then press Start (still holding them) to begin the game.** A different sound confirms it.

```
E5EB  lda $2B,x / and #$10     ; this player pressed Start
E5F1  lda $0E,x / bmi no       ; joins left (starts at 3)
E5F5  lda $11,x / bpl no       ; not already playing
E5F9  lda #$03 / sta $11,x     ; 3 lives
E5FD  dec $0E,x
E611  lda $29,x                ; held buttons
E613  cmp #$D4                 ; exactly A+B+Start+Down
E617  lda #$05 / sta $11,x     ; 5 lives
E61B  lda #$0B / jsr $9148     ; special sound
```

- Each player is checked separately on their own controller, so both can have 5 lives.
- No other button may be down: the comparison is exact.
- The same routine handles every place where a player can join: title screen ($E5E1), the opening scenes
  ($D59D, $D644, $E70A) and the **continue countdown** ($E7AC). So the code also gives 5 lives on each continue.

`$11`/`$12` are the lives counters: bank 0 $A3A2 takes one away at each death.

Seen in MesenCE: `$11` is 5 as the game begins. On PRESS START TO CONTINUE the same buttons give 5 lives, and Start alone
gives 3. I set the lives to 0 by hand to get there.

### Other checks

| Address | Check | Use |
|---|---|---|
| bank 0 $83BA | Start, either pad | pause |
| bank 0 $A1C0 | any new button | pressing buttons quickly shortens a timer in play |
| bank 1 $D56C, $D614, $D7A4-$D9EA, $DA6B, $E55D-$E679 | any button | skips scenes and title pages |
| bank 0 $9F65, $A03F; bank 5 $F47B, $F580 | masks | the game limits which buttons work for a while |

No stored sequences, press counters or hidden stage select were found.

### Reset

`$82AB` clears RAM except `$FD-$FF`. The first title page sets `$FD` = $28. After a Reset, that value lets any
held button skip the opening company screen ($E4DA), which cannot be skipped after power-on. This is only a
convenience, not a cheat.
