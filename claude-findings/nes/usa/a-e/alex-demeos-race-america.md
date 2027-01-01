# Alex DeMeo's Race America (U)

Alex DeMeo's Race America (USA).nes

- MD5: 6744feace3165d37e66caea7d2c7e459
- SHA1: 7a439c3a35e9d546d223bf8df993447a5151bcb9
- SHA256: c5c1e4fe4e8f058ee01e62d00752b74437fb28e1e8cf3d6f145a2486f5533a74

## Secrets

### A faster car

1. Plug in a second controller and switch the console on. The first page shows the copyright notes (1991 MILTON BRADLEY COMPANY ...).
2. While this page is shown, press **all eight buttons at once**, shared between the two controllers. For example: **A + B + Select + Start + Up + Left** on controller 1 and **Down + Right** on controller 2.
3. Start a game for **one racer**.

Your car now has a higher limit for its speed than the computer's car.

Confirmed: tried in the emulator: the limit is 200 instead of 192 in the numbers of the program. We did not drive a whole race. By the code it does nothing in a game for two.

### Names that change your opponent

In a game for one racer, type one of these names. Your opponent then gets another name:

| Your name | Your opponent |
|---|---|
| PROTECTOR | ALEX DEMEO |
| VICTORIOUS | VICKY DEMEO |
| IN GODS IMAGE | TIFFANY DEMEO |
| FOLLOW CHRIST | CHRISTOPER D |
| LITTLE LAMB | RACHEL DEMEO |
| GREATEST TRUTH | JESUS IS LORD |

Confirmed for PROTECTOR: tried in the emulator, with the name put in by hand. The other five are from the same list in the code.

### Skip the name and the choice of the car

1. Start a game and choose the number of racers and the opponent.
2. On the page where you type your name, or on a page that shows a car, press **B + Select** together.
3. The page LEG #1 comes at once. If you did not type a name you are called JOHN DOE.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $CAC3, RESET $FFF1, IRQ $CBB5.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 4 $8295, bank 7 $CE47. Buttons in `$0420`, `$0421`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Skip to the first leg

Press **B + Select** together on the name page or a car page: bank 0 $85CB calls $8B57, which goes on to the first leg.
An earlier version of this file said that it starts the race again. That was wrong.

Seen in MesenCE (26 December 2026): B + Select on the page for the name, and on the two pages with the data of a car, ran $85D4 once and led straight to the page LEG #1. During the race $85CB never ran and the buttons did nothing. The title, the page 1 OR 2 RACERS and the page for the opponent do not use it either.

### The faster car

- Bank 0 $920D runs on page `$0660` = 0, the copyright page: if `$0420` OR `$0421` = $FF, bit 7 of `$0591` is set and a sound is played.
- Bank 2 $A10C, start of the race: if bit 7 is set in both `$0519` (the computer drives the second car) and `$0591`, `$52` = $C8 and `$5F` = $22, otherwise $C0 and $20. The second car (`$6B`, `$78`) always has $C0 and $20.

Seen in MesenCE (31 December 2026): with the eight buttons `$0591` = $80, and at $A11C `$52` = $C8, `$5F` = $22. Control run: 0, $C0, $20.

### The six names

Bank 0 $886F compares your name `$0661` with the six names at $890F (14 letters each, A = 2, space = 1). If one fits, the name at the same place of the list $88BB is copied to `$066F`, the name of the opponent.

Seen in MesenCE (31 December 2026), name written to `$0661` by hand, then END: PROTECTOR: `$066F` = ALEX DEMEO. Control run with one wrong letter: LANCE SLICK stays.
