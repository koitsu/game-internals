# Winter Games (U)

Winter Games (USA) (Rev 1).nes

- MD5: dd847974ed978b20701e79cc56ece7c2
- SHA1: 0ebc71206e0d603f5a4e50914297db6549a09c58
- SHA256: d48ca0f2f1cdf1a72890d7751f5d959da6b4407053c8324c9f08a43462edc527

Winter Games (USA).nes

- MD5: bc163d5c24a9f3c3b76d1d891196a689
- SHA1: 410de2dad9e5c7c8b9d6c8d66c1cb2d3f98ef3b7
- SHA256: 00755760399f974887b3af828af396b4135418c0159eb09ac1b883df791dabfa

## Secrets

None found. The Japanese disk version has a two-controller combination that erases the saved records. The cartridge still has that piece of code, but it is never used, because the cartridge saves nothing.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $06FB, RESET $C040, IRQ $E295.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: each part of the game has its own copy: bank 7 $E395 (`$0271`), bank 0 $9347 (`$03EF`) and $AECD (`$0321`), bank 1 $9077 (`$0368`), bank 2 $995F (`$034B`), bank 3 $8BEF (`$0364`).
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### The leftover

Bank 7 $D015 (Rev 1) and $D03F (first release) test controller 1 for `$11` (A+Up) and controller 2 for `$22` (B+Down) and then clear the records at `$0232`. The code around it calls $E1F8, $E237 and $E239. On the disk system those are BIOS routines that load and save files; in the cartridge they are the middle of other instructions. So this part cannot work, and it is only left over from the disk version.

Seen in MesenCE (26 December 2026): in Rev 1 none of this code ran from power-on to the player screen.

### Version: first release

Mapper 1, 8x16K PRG, no CHR ROM. NMI $06FB, RESET $FFF0, IRQ $E2BF. The program is the same, but many addresses are `$2A` higher.

### Reset

Bank 7 $C07D: if `$0103` is not $53, the records at `$0232` are cleared. So they stay when you press Reset, until you switch off.

The other button tests are the menus, the sports and Start for the pause.
