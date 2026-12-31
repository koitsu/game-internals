# Cobra Command (J)

Cobra Command (Japan).nes

- MD5: 625e1eb431fe6c3ff0fe67f4801776c5
- SHA1: bca75f6850c58538284ef2423ca65166239b87e6
- SHA256: a15540d97e471519cbed8db3087280559a698a3bbb0ba627e5058f0c5f9e94f8

## Secrets

### 254 continues

You need two controllers.

1. Hold exactly **A + B** on **controller 2** while the helicopter flies in at the beginning. Keep holding.
2. Press **Start** for the title screen and **Start** again to begin, still holding A + B.

You have 254 continues or more instead of 4.

Confirmed: tried in the emulator. The [American version](../../usa/a-e/cobra-command.md) wants other buttons (A + B + Left).

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C749, RESET $C000, IRQ $C7D5.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$00`/`$01` raw. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$C267 copies controller 2 to `$0313`; on the title $C2D5 renews it. Bank 3 $802A `cmp #$C0` stores $FF instead of 4 in the number of continues `$F3`, which is counted down at $81B8 and $821E.

Seen in MesenCE: `$F3` = $FF in the first stage, and 4 without the code.
