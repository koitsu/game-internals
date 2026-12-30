# Barbie (U)

Barbie (USA) (Rev 1).nes

- MD5: 79e00b14f5861780646d459467a35fb2
- SHA1: a04f4d1a57cc88bda024619ba13574e0f0d18510
- SHA256: 5202e12a9bbb2e8a94fd8bb16db1178fa2ffb3a1f14e2b430dd0942ceb33374d

Barbie (USA).nes

- MD5: 04b910bf604c3df39ea24fbdf47b0514
- SHA1: 4c3fe5f2a773da78edea36cdd9ea8ed5af66ac58
- SHA256: 9391b2a0dbcb7a87b9548171273e349c406f5a310b268b70aa9313a4ef9486e4

## Secrets

### Hidden names

The names of three groups of people are hidden on the first screen with the copyright text.

1. Hold **Select** and press **Reset**. Keep holding Select; if you let go, start again.
2. While the first screen is shown (about 7 seconds), press **A, B, Up, Down, Left, Right, A, B** on controller 1. After a wrong button start again.

CHRISTINE, ROBERT, SCOTT, VICTOR and JEFFERY WESTEFELD appear at the top, and the screen stays. To go on, press **Reset**. (By the code, holding exactly **A + B** also leaves it; that was not tried.)

Confirmed: tried in the emulator. Pressing Select only after the screen had appeared did not work.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $CCD0, RESET $FFF1, IRQ $CD19.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$0465` held, `$04CE` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Rev 1: bank 0 $AB18 wants Select in `$0465`; without it $AB22 jumps past the pad routine, so Select must already be held when the screen begins. $AB43 compares `$04CE` with the table $ABA4-$ABAB, read backwards with the counter `$075C` (8 to 0). The text is at $ABAC, the timer is `$074C`/`$074D`, and the exit is at $AB56.
- First release: the same code at $AB3B-$AB45, table $AB99, exit $AB4B.

Seen in MesenCE: `$075C` = 0 and the names, in both releases.
