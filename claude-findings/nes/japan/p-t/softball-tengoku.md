# Softball Tengoku (J)

Softball Tengoku (Japan).nes

- MD5: 570a844d730e144fb32d9aed50941815
- SHA1: f4ad3e7c950de17e54a51d0871128d394b2fef5c
- SHA256: 683f4fef7757fa7f90919331b546dc88ca26ba6b2139df1450e00e22d1565a40

## Secrets

### Free camera

You need two controllers. Be quick; the title screen does not stay long.

1. On the title screen hold **Up** on **controller 2** and press **A** 6 times. Then hold **Down** and press **B** 4 times.
2. Press **Select** on controller 1.
3. In the game hold **Start** on controller 1. The **D-pad** moves the camera.

Confirmed: tried in the emulator. The camera moves only while the whole field is shown, that is after the ball was hit.

### Hidden picture

You need two controllers.

1. While the home run show runs, hold **Up** on **controller 2** and press **A** 3 times. Then hold **Down** and press **B** 6 times.
2. Press **Select** on controller 1.

A picture appears that nothing else in the game shows. In the American version it is a drawing of the makers as cave people. Press **Reset** to leave it.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $D397, RESET $C001, IRQ $D558.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$2E`/`$30` held, `$2F`/`$31` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Camera: $D5EE, `$06DE` = 1; used at bank 2 $80A5.
- Picture: bank 6 $B824, `$29` = 0 and `$28` = $0E.

Seen in MesenCE: `$06DE` = 1.

Seen in MesenCE (30 December 2026): after a hit, with Start held, $821F ran 49 times.
