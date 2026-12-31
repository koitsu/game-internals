# Jikai Shounen Met Mag (J) (disk)

Jikai Shounen Met Mag (Japan).fds

- MD5: 721d8fba35827af3d37f30f11b245e21
- SHA1: 6e6750fa06e1565fcefaaa1a91ee02e28be5b356
- SHA256: cda5bb2f2f743830d1d6beedb3eb34191d31a2cdcadda4059e51687ffb9220a5

## Secrets

### Lives never run out

You need two controllers.

1. Hold **A + B** on controller 2 at the moment you lose a life. No life is taken away.

**Select + Down** on controller 1 gives up a stage. With A + B held on controller 2 that costs nothing.

Confirmed in the emulator by giving up the first stage: one life less without controller 2, none with it.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code; confirmed in MesenCE.**

Buttons: `$F7`/`$F8` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

File 4 $B02E: `$F8` and $C0 = $C0 skips `dec $80` (lives). $B14B: Select + Down.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): Select + Down in stage 001. Without controller 2 `$80` went from 5 to 4 and the screen from x4 to x3; $B036 (`dec $80`) ran. With A + B held on controller 2 `$80` stayed 5, the screen stayed at x4, and $B036 did not run.
