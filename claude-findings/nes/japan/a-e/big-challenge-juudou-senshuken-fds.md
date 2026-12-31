# Big Challenge! Juudou Senshuken (J) (disk)

Big Challenge! Juudou Senshuken (Japan).fds

- MD5: 73ed8cca3f3db319866d93bd13c249de
- SHA1: 9293c072d53f1c52175627a1848afc8613713fbf
- SHA256: bd0e8aeadcd26cc87ed645dea9a91780560babee1ea296fa538384f0419c8472

## Secrets

### Names of the makers

You need two controllers.

1. The last screen of the game is a newspaper (ジャレコスポーツ) that says that you go to the Olympic Games. Press **Start** on controller 1.
2. Then hold **A + B** on controller 2. The page STAFF appears, with the names of the makers.

Confirmed: tried in the emulator. The last screen was started by hand, not reached by winning.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; run in MesenCE, with the last screen started by hand.**

Buttons: `$F7`/`$F8` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

File 8 (END_MAIN) $A034: Start on `$F7`; $A046: `$F8` and $C0 = $C0 goes to $A054.

### Emulator notes (December 2026)

The state `$E0` was set to 9 on the title by a small patch in memory ($810E then loads END_MAIN from side A). A + B on controller 2 before Start does nothing; after Start the page STAFF comes.
