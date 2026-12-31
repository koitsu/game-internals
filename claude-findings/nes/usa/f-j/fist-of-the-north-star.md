# Fist of the North Star (U)

Fist of the North Star (USA).nes

- MD5: 86f8e2204160b5d25165d8faee8f7c5c
- SHA1: c3051cc517d661c164cedb4fc15d2958ab862ccc
- SHA256: 3dc55cd062eb2d1a5d5d9352d9ad96a064afd07393e1327edf6f9002c9697a78

## Secrets

### Hidden doors

At certain places in stages 2, 3 and 6 you can walk through a door to another part of the stage.

1. Stand on the ground at the door.
2. Hold **A + B + Right** together.
3. The hero walks off to the right by himself and comes out somewhere else.

The two doors that were looked at are drawn as open doorways, so they are easy to see. In stage 3 these doors are the only ways to other parts. Where exactly the other doors are was not looked at; their positions are listed as numbers in the technical details.

Confirmed for one pair of doors in stage 2: tried in the emulator.

### Leftover

Other tools of the developers (a stage select and a start with full power) are still in the game, but they are switched off.

## Technical details

Mapper 2, 8x16K PRG. NMI $CE32, RESET $C000.

Status: **from code; one pair of hidden doors and the power options were run in MesenCE.**

Pad routines: bank 7 $D1AB (game) and bank 5 $96EE (title). `$02` held, `$04` new for controller 1; `$03`/`$05` for
controller 2. A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: hidden doors with A + B + Right

At certain spots, standing on the ground, **hold A + B + Right together**. The hero walks off to the right by himself
and comes out somewhere else in the stage. Ordinary passages in this game work by jumping out of the top of the
screen or falling out of the bottom; only these need buttons:

```
E287  lda $02
E289  and #$83        ; A, B, Right
E28B  cmp #$83
E28D  bne $E25F       ; not all three: nothing
E28F  lda $32
E291  cmp #$C0        ; on the ground
E293  bcc $E25F
```

The spots, from the table at $E367. A position is screen number and X within the screen, in hex, and the hero
must be within 16 pixels of it:

| Stage | Door at | Comes out at |
|---|---|---|
| 2 | 05:C8 | 1E:80 |
| 2 | 07:50 | 1F:80 |
| 2 | 1E:C8 | 05:80 |
| 2 | 1F:C8 | 07:80 |
| 3 | 02:40 | 09:80 |
| 3 | 08:70 | 03:80 |
| 3 | 0A:E0 | 0C:80 |
| 6 | 1A:B0 | 36:80 |
| 6 | 37:20 | 1A:80 |
| 6 | 22:B0 | 38:80 |
| 6 | 39:20 | 22:80 |

In stage 3 they are the only passages.

Seen in MesenCE, for the pair 05:C8 and 1E:C8 in stage 2, with the stage and the hero's place set by hand: A + B + Right leads from one to the
other in both directions. Both doors are drawn as open doorways, so they are not hard to find. The other spots were not looked at.

### Cut-off: controller 2 code on the title screen

When leaving the title, $9122 checks for **A + B + Down + Left held on controller 2** and a counter `$E3` of at least 10.
Then it sets `$0D`. This does nothing for a player here, for two reasons:

- `$E3` counts pulses on data bit 2 of $4016. That is the Famicom's **microphone**, which the NES does not have.
- `$0D` reverses the directions of controller 2 and hands the game over to controller 2, but the code that does the
  handing over ($D1C8, $9701) is jumped over by $D1C5 and $96FE. Nothing calls it.

### Cut-off: stage select and power options

Two pad checks were switched off by changing their mask to 0:

| ROM byte | Now | What it did |
|---|---|---|
| Bank 5 $9096 | $00 | On the title, the masked button moved a starting stage number `$EE` forward |
| Bank 7 $C08D | $00 | Buttons held when starting: A (bit 0) began at power level 7; B (bit 1) was meant to skip the death code ($CCB6, $C5DA) |

They cannot be reached with a controller.

Seen in MesenCE with $C08D changed to $03 in the emulator's memory: holding A while starting gives all seven power stars, until the first life is
lost. **Holding B does nothing even then:** the flag `$03E6` is set at the start but is 0 again during play, so Ken loses energy and lives as usual.
The stage number option was not run.

### Other checks

| Where | What it does |
|---|---|
| Bank 5 $90BD | Title: Select switches between the two modes |
| Bank 7 $CD32 | A + B at power level 6 or more throws a shot; an ordinary move |
| Bank 7 $D0CF | Game over: Select chooses, Start confirms |

### Reset

RESET compares eight bytes at $0108. If they match, zero page is cleared only below $EE, so `$EE`-`$FF` (stage, mode and Continue data) survive.
There is no button check and no Reset counter.
