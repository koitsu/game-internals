# Bio Miracle Bokutte Upa (J) (disk)

Bio Miracle Bokutte Upa (Japan).fds

- MD5: 57a1e7555064c2dbe3e2e6a82785d9f9
- SHA1: 58db028d52c3a538c92881eafbc1c154e02f9241
- SHA256: ff6b701acba09e6c044991a8bba771ee05f105a3930f36b196e52a03268f3e95

## Secrets

### Stage select

1. On the title screen hold **A + Select + Up** on controller 1 and **B + Down** on controller 2.
2. The number 1-1 appears under PUSH START KEY.
3. Press **Select** to raise it: 1-2, 1-3, 2-1 and so on.
4. Start the game with **Start** and change the disk side when the game asks for it.

Confirmed in the emulator: games were started in 1-1, 2-1 and 4-1.

The [version on cartridge](bio-miracle-bokutte-upa.md) has the same secret; there A raises the number instead of Select.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Stage select on the title

On the title screen hold **A + Select + Up on controller 1** and **B + Down on controller 2**: you can choose where to start.

File 2 $65CA compares the held buttons `$F7` with $A8 and `$F8` with $44 and sets `$1D` = 1. From then on $65EC turns the stage number `$22` into world (`$35`) and stage (`$40`), three stages for each world.

Seen in MesenCE (26 December 2026): the number 1-1 appears under PUSH START KEY. **Select** raises it: 1-2, 1-3, 2-1 ... (seen up to 5-1). Started with the numbers 1-1, 2-1 and 4-1 (`$22` = 0, 3, 9), the game showed WORLD 1-1, WORLD 2-1 and WORLD 4-1 and the stages were different.

### Other places with more than one button

- file 2 $65CA: `lda F7; cmp #A8; bne 65DA; lda F8; cmp #44; bne 65DA; lda #01; sta 1D` (A + Select + Up)

The number goes up to 17 (6-3) and then back to 0 (file 2 $AD89).

The other uses of `$F5` and `$F7` are the page at the start (bank 2 of the disk, $ACA8), walking, jumping, hitting with B ($9096) and Start for the pause ($B7DF). Controller 2 (`$F8`) is used only for the stage select. The demo plays from the table at $64C8.
