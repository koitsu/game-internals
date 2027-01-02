# Highway Star (J)

Highway Star (Japan) (Famicom 3D System).nes

- MD5: 64e3cb9b6c0ee1d095948423a5bdddec
- SHA1: fe67ab2e621cef0fb889c4cceb86a482e27d380d
- SHA256: 10d959634397ef11af360782e15b31a8980cab866683fe01da10895a3d6b4972

## Secrets

### Choose the course

1. Press **Start** on the title and **Start** again to choose the car. Now you see the car on the road and PRESS START TO BEGIN.
2. Press **B** once for the second course, twice for the third, and so on, up to 7 times for the eighth.
3. Hold **Up + Right** and press **Start**.

Confirmed: tried in the emulator.

### See the ending

Go to the same picture with the car on the road. Press **B** at least **60** times, then hold **Up + Right** and press **Start**.

Confirmed: tried in the emulator.

### Go on at the last course

After you have lost, the picture with the car on the road comes back. Hold **A** and press **Start**. You begin at the course you reached last.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $FF38, RESET $FE89, IRQ $FF5E.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $CF22, controller 1 only. Held buttons in `$2E`. Presses are counted: Start in `$32`, Select in `$EA`, B in `$34`, A in `$33`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The codes

Bank 7 $CF97 adds 1 to `$34` for every press of B. At Start, $CECA looks at the held buttons `$2E`, but only while `$E3` is not 0, that is on the picture with the road.

- Up + Right ($09): `$E5` = `$FA` = `$34` mod 8, the course. If `$34` is 60 ($3C) or more, `$E5` = 8 and the ending starts ($CEE1).
- A held ($CEB7): `$E5` keeps the course of the last game. Without A it becomes 0 ($CEC2).

Seen in MesenCE (26 December 2026): B three times: COURSE 4 RUINS OF ATHENS; seven times: COURSE 8 LAST SEASIDE RUNNING; no B: COURSE 1; 62 times: the ending with CONGRATULATIONS and SEE YOU AGAIN. Course 4 lost, then A + Start: COURSE 4 again; Start alone: COURSE 1.

Seen in MesenCE (1 January 2027): you do not have to wait for the demo, as we wrote here before. After Start, Start (title, car) `$E3` is 1. B three times and Up + Right + Start gave COURSE 4, 62 times `$E5` = 8. Controls: B three times and Start alone, and A + Start in the first game: `$E5` = 0.

### The other button tests

Select switches the 3D mode, also while you drive ($CE9D). Up with A ($C52F) changes the power of the engine, Down the music ($DAC7). Bank 5 $A01A is the choice before the title. In the game the first Start stops it and the second goes on ($CEED). After Reset `$0102` and `$0103` ($FEE2) only decide if the opening is skipped.

The American version, [Rad Racer](../../usa/p-t/rad-racer.md), has the same three codes at the same addresses.
