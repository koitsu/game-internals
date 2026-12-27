# Blaster Master (U)

Blaster Master (USA).nes

- MD5: defdc476e96dd44b4863e360456b8cd3
- SHA1: 0b4599955d7eb11c4f67b778637b58bf879510b4
- SHA256: bc527d5fc8000e3ef5e7bade10ed6f8300785ccf068b2a9d06869cd2c235aeb3

## Secrets

No secret button code that works was found.

Two tools of the developers are still in the game: test buttons on controller 2 and a menu for choosing the start area. No buttons can reach them. They worked in the emulator only after the game itself was changed.

## Technical details

Mapper 1, PRG 8x16K, CHR 16x8K. NMI $EB7E, RESET $FFF4 (-> $F23B), IRQ $EB97. Last bank fixed at $C000.

Status: **from code; the controller 2 test buttons and the start area selection were run in MesenCE, with the program changed in memory.**

### Result: no working secret codes, but leftover developer tools

Pad routine $E8A9/$E914: held `$F7`/`$F8`, new `$F3`/`$F4` (pad 1 / pad 2), `$F5` = new with auto-repeat.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

#### 1. Controller 2 test buttons (cut off)

The main loop ends like this:

```
C430  bit $FFF3
C433  bvc $C3D5      ; back to the loop
C435  jmp $C3D5      ; back to the loop too
C438  lda $F4 ...    ; controller 2 buttons: never reached
```

Both ways go back to the loop, and nothing else in the ROM jumps to $C438-$C45F. The unused code would do this:

| Controller 2 | Code | Effect |
|---|---|---|
| A | `$03FB` = $FF | **all eight bosses count as beaten**: one bit per area (bank 4 $9F7C tests it, $A103 sets it after a boss) |
| Up | event 3 ($D1EF -> $C4BD) | switches between the game's two play modes (`$C5` bit 0) |
| B | `$C3` = $FF | fills the on-foot gun power gauge (drawn at $C839, read at bank 4 $8E65 when shooting, lowered at $8E13) |

#### 2. Start area selection (cut off)

$F465 draws "SELECT START AREA AND PRESS START" (text at $F525): Up/Down choose an area 1-16, Start begins.
No instruction in the ROM calls it.

Seen in MesenCE with the jump at $C435 changed to lead to $C438 in the emulator's memory: controller 2 B fills the gun power (`$C3` = $FF), A sets
`$03FB` = $FF and Up changes `$C5` from 0 to 1. After Up the screen was black for the 400 frames watched. What `$03FB` = $FF does was read from the
code, not seen in play.

With the call at $C2C3 (new game) changed in the emulator's memory to call $F465, the start area screen appears with the number 01. Up four times gave 05,
and Start began the game in area 5, in the water.

Neither can be reached with any button input. They would need a changed ROM or a cheat device, for example by making
the jump at $C435 lead to $C438.

### Working checks

| Address | Check | Use |
|---|---|---|
| $F561 | Start | title |
| $C411 | Start | in play: pause (`$15` bit 0) or the weapon screen |
| $C407, $E2D6 | Start | ends the demo |
| $F88C | Left, Right | weapon screen: choose (`$BA`) |
| $F775-$F7B7 | Up, Down, Select, Start | continue / end |
| bank 6 $8624, $888C | Select | leave / enter the tank |
| bank 6 $817E-$9662 | A, B, directions | play |

A new game gives 5 continues (`$037E`, $C2C6). No sequences, press counters or odd button combinations were found.

### Reset

$C256: if `$03F3` = 1 and `$03F4` = $23, RAM is not cleared. The game still goes through the title, and a new game sets
its own values again, so pressing Reset has no hidden effect.
