# P.O.W. - Prisoners of War (U)

P.O.W. - Prisoners of War (USA).nes

- MD5: 64563438e7c000895be4e40f1203abd4
- SHA1: 8ba7f74d4f8a64dd13a33bdbd67c0f73efa9a1ef
- SHA256: 5e121d8da5600dda436c248369930570afc5015f064f5147bf73d59ebc387733

## Secrets

### 20 lives

1. On the title menu (START / CONTINUE) press **A, B, B, Up, Up, Down, Left** on controller 1. You have about 12 seconds before the demo starts.
2. Press **Start**. You have 20 lives instead of 2.

After a wrong button start again.

Confirmed: tried in the emulator.

### Leftover

A stage select of the developers on controller 2 is still in the game, but it cannot be reached.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C053, RESET $C000, IRQ $C0CE.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: $C111, called from NMI. Held `$22` (pad 1) / `$23` (pad 2), new presses `$24` / `$25`.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: 20 lives

On the title menu (START / CONTINUE), on controller 1:

**A, B, B, Up, Up, Down, Left**, then Start.

The game then begins with 20 lives in place of 2. A wrong button starts the sequence again. The menu gives
way to the demo after about 12 seconds.

```
83A5  jsr $C5F1            ; every frame of the title menu
C5F1  lda $24 / beq done   ; new presses, pad 1
C5F5  ldy $92              ; how many are right so far
C5F7  and $C60E,y          ; 80 40 40 08 08 04 02
C5FA  beq reset
C5FC  iny / cpy #$07 / bcc store
C601  lda #$14 / sta $043A ; lives = 20
```

`$043A` is set to 2 at $82BC, when the title screen is built, and is the number the lives counter prints.

Seen in MesenCE: the counter in the game shows 20. It is 02 without the code.

### Leftover: stage select on controller 2 (cannot be reached)

$C615-$C67C follows the code table directly. On controller 2, A switches a stage number on and off on the
screen, Right steps it from 1 to 5, and B starts that stage (`$47`). Nothing in the ROM calls $C615: there is
no JSR or JMP to it and its address is in no table. No button can start it.

### Other checks

| Where | What |
|---|---|
| $83A8 | title: Start begins, Select moves between START and CONTINUE |
| $C67D | Start pauses |
| $CD87 | demo: plays recorded buttons, Start ends it |
| $CED6 | A+B together is the jump kick |

### Reset

RAM is cleared. No Reset counter.
