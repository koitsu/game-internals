# Fire 'n Ice (U)

Fire 'n Ice (USA).nes

- MD5: 35fe029d185e1355253861f4e319e883
- SHA1: d10ac3ad454ea9298c86008efd62d2bea148ac04
- SHA256: ae888cb8086316a131fc0a8b4e33e134eb3bba3d2687b701649281efc35bfcf6

## Secrets

### 50 extra levels and a sound test

These levels are not part of the normal game. This menu is the only way to them.

1. On the title screen hold **Select** and press **B ten times**. If you let go of Select, start again.
2. You see STAGE 101 TO 150, then a menu with ROUND and SOUND:
   - **Up** and **Down**: switch between ROUND and SOUND
   - **A** and **B**: next and previous number
   - **Select + A** or **Select + B**: 10 rounds forward or back
   - **Start**: play the round or the sound

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E003, RESET $E000.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: bank 7 $F3D7. Controller 1 is `$04` held, `$06` new; controller 2 is `$08`/`$0A` and is not used for
any code. A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: 50 extra levels and a sound test

**On the title screen, hold Select and press B ten times.** A menu with the lines ROUND and SOUND opens.

```
89B5  lda $04
89B7  and #$20        ; Select held?
89B9  bne $89BE
89BB  sta $E2         ; no: count back to 0
89BD  rts
89BE  lda $E2
89C0  bmi $89C7
89C2  lda #$80        ; first frame with Select: start counting
89C4  sta $E2
89C6  rts
89C7  bit $06
89C9  bvs $89CC       ; new press of B
89CB  rts
89CC  inc $E2
89CE  lda $E2
89D0  cmp #$8A        ; ten presses
```

Letting go of Select starts the count again. The title loop (bank 7 $EB71) calls this on every frame.

In the menu (bank 0 $863D):

| Button | Effect |
|---|---|
| Up, Down | Switch between ROUND and SOUND |
| A / B on ROUND | Next / previous round |
| Hold Select + A / B on ROUND | 10 rounds forward / back |
| Start on ROUND | Play the round |
| A / B on SOUND | Next / previous sound, 0 to $77 |
| Start on SOUND | Play the sound |

- The rounds are numbers 100 to 149 in the code. The normal game's map has 10 worlds of up to 10 levels
  (0 to 99), so **these 50 levels are extra, and this menu is the only way to them**.
- After a finished round the game goes back to this menu's mode with the next round selected ($9D42).

Seen in MesenCE: an animation says STAGE 101 TO 150, then the menu shows ROUND 11-1 and SOUND 00. Two presses of A and Start begin round 11-3.

### Other checks

| Where | What it does |
|---|---|
| Bank 0 $A098 | A cursor screen with the usual D-pad, A, B, Select and Start |
| Bank 0 $A6A6 | Pause menu: Start and Up/Down |
| Bank 4 $817F | Start skips the opening once it is allowed |

### Reset

RESET clears memory without looking at the pad. No Reset counter.
