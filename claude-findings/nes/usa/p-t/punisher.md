# The Punisher (U)

Punisher, The (USA).nes

- MD5: acfccd5290264f7c5cd9608d13440578
- SHA1: 0ebc706efb7b098c34e1e074328485655fd8b749
- SHA256: b8e8a41deeb9c06a76f95dc7a3078f89de534511c7cde2979eff23932cdbe3da

## Secrets

All five codes are for **controller 2**. Enter them on the **SELECT MISSION** screen, before you choose a mission with controller 1. A sound plays after a right code. You can enter several, one after the other.

### Double health

**Left, Right, A, Right, B, Up, Up, A**. You start with twice the health. It can be entered up to 4 times.

Confirmed: tried in the emulator.

### 999 bullets

**Right, A, B, B, B, A, Left, A**. You start with 999 bullets, not 250. It can be entered up to 2 times.

Confirmed: tried in the emulator.

### Second extra weapon

**A, B, B, Up, Up, Left, Down, A**. You start with the second extra weapon and 25 shots for it. Up to 2 times.

Confirmed: tried in the emulator.

### First extra weapon with 999 shots

**Up, A, A, A, A, Left, Left, Down**. You start with the first extra weapon and 999 shots for it. Up to 2 times.

Confirmed: tried in the emulator.

### Finish a level with Select

**Down, B, A, B, Up, Down, Down, Right**. Then press **Select** during a level to finish it at once. The code can be entered only once, but Select works in every level.

Confirmed: tried in the emulator. Select was used in the first stage.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E6E6, RESET $E54A, IRQ $E712.

Status: **read in the code; confirmed in MesenCE.**

Buttons: `$02F7` / `$02F8` held (controller 1 / 2), `$02FB` / `$02FC` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 7 $FF16 (called from the mission screen, $D9B0) compares `$02FC`, the new buttons of controller 2, with five lists of 8 at $FF90. `$0132` counts the right presses, `$0131` is the list.
- $FF63 allows list 0 four times, 1-3 twice and 4 once (`$0133`-`$0137`, limits at $FF83), and sets bits 01, 02, 04, 08, 10 of `$0130`.
- 01: $E6D3 health `$0312` = $40, not $20. 02: bank 1 $9946 bullets `$0316`-`$0314` = 999. 08: $995A weapon `$0313` = 1, `$0319`-`$0317` = 999. 04: $997C weapon 2, `$031B`, `$031A` = 25.
- 10: $C9CD and $E2D4 look at Select on either controller and set `$030C` = 1.

### Seen in MesenCE

Without a code: health $20, bullets 250, no weapon. With the codes the values were as above. The fifth code gave `$0130` = $10.

Seen in MesenCE (31 December 2026): after the fifth code Select in stage 1 set `$030C` to 1: STAGE 1 COMPLETED, 0 of 5 enemies, then the next stage. Without the code Select did nothing (`$030C` = 0).
