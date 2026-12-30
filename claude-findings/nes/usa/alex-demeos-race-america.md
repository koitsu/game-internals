# Alex DeMeo's Race America (U)

Alex DeMeo's Race America (USA).nes

- MD5: 6744feace3165d37e66caea7d2c7e459
- SHA1: 7a439c3a35e9d546d223bf8df993447a5151bcb9
- SHA256: c5c1e4fe4e8f058ee01e62d00752b74437fb28e1e8cf3d6f145a2486f5533a74

## Secrets

### Skip the name and the choice of the car

1. Start a game and choose the number of racers and the opponent.
2. On the page where you type your name, or on a page that shows a car, press **B + Select** together.
3. The page LEG #1 comes at once. If you did not type a name you are called JOHN DOE.

Confirmed: tried in the emulator.

The rest of the game was only checked by a script, so other secrets may have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $CAC3, RESET $FFF1, IRQ $CBB5.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 4 $8295, bank 7 $CE47. Buttons in `$0420`, `$0421`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Skip to the first leg

Press **B + Select** together on the name page or a car page: bank 0 $85CB calls $8B57, which goes on to the first leg.
An earlier version of this file said that it starts the race again. That was wrong.

### Other places with more than one button

- bank 0 $85CB: `lda 0420; and #60; cmp #60; bne 85DA; jsr 8B57; jmp 85DD; jsr 85DE; rts` (B + Select)

Seen in MesenCE (26 December 2026): B + Select on the page for the name, and on the two pages with the data of a car, ran $85D4 once and led straight to the page LEG #1. Without a name the player was called JOHN DOE. During the race $85CB never ran and the buttons did nothing. The title, the page 1 OR 2 RACERS and the page for the opponent do not use it either.
