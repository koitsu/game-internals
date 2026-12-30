# Bases Loaded 4 (U)

Bases Loaded 4 (USA).nes

- MD5: 5765b54890e1003577819e29ab3a0e5c
- SHA1: fc7149a5350be337a29e0c414b4a15b0e8c4eb6e
- SHA256: 81063cff8fdeae82e6b20747ea676cf1a5c901c1fc7c54c6e03c6a7042f1f92a

## Secrets

### Music test

1. On the title screen choose PLAY and press **Start**. The menu REGULAR SEASON / EXHIBITION comes.
2. Hold **A + B** on controller 2 and press **Start** on controller 1. MUSIC TEST opens.
3. Controller 1: **Left** and **Right** choose the music, **A** plays, **Start** stops. Controller 2 does the same for the sound effects.

To leave it, press **Reset**.

Confirmed in the emulator: the screen opens and the number changes.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C131, RESET $FD4E, IRQ $C227.

Status: **from code; run in MesenCE.**

Buttons: `$32`/`$33` new, `$34`/`$35` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 6 $A60F: `$35` and $C0 = $C0 sets the screen to `$2E` = $83, `$2F` = 2 (bank 10 $8C01).

Seen in MesenCE (26 December 2026): MUSIC TEST with BGM NO.00 and SE NO.00; Right changed BGM to 01.
