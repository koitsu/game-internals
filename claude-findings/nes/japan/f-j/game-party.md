# Game Party (J)

Game Party (Japan).nes

- MD5: 29c6a9a7deeda6370736d1a722526849
- SHA1: 792ca77433314439795086413dcc311dad794c85
- SHA256: fab3a7869831c036cc45e9870dc76c176e97ec0c26761a3cb553f8c8ae42525a

## Secrets

### Look around freely

You need two controllers.

1. Hold **A** on controller 1 and **B** on controller 2, and nothing else, while you switch the console on or press **Reset**.
2. Start a game as usual. **Select** on controller 1 frees the view. The **d-pad** of controller 2 now moves the view.
3. **Start** goes back to normal.

Confirmed: tried in the emulator with AIR HOCKEY, from power-on. Without the buttons at power-on Select and controller 2 did nothing. An earlier version of this file said that the buttons are held when a game begins, which was wrong.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C103, RESET $C100, IRQ $C106.

Status: **from code; run in MesenCE.**

Buttons: `$2F`/`$30` new, `$31`/`$32` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 7 $C180: `$31` = 1 and `$32` = 2 set `$04AB` to $80. $E4B7-$E4D7 scroll the view with controller 2.

Seen in MesenCE (30 December 2026): $C180 is part of the start of the program (RESET $C100, $C109) and ran once, 4 frames after power-on. `$04AB` = $80 stayed set; Select made `$04A1` 1, Start 0.
