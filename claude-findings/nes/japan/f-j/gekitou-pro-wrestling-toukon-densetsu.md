# Gekitou Pro Wrestling!! - Toukon Densetsu (J)

Gekitou Pro Wrestling!! - Toukon Densetsu (Japan).nes

- MD5: 90fe2755677a859ad3cbf46b05b9bc9c
- SHA1: 4199794da39ad4a894212c4668fe529c777ce008
- SHA256: be0cc999e47b7f6cff3be49dee8978634f52ec6b40accf9f2fef9825e328be0f

## Secrets

### Sound test

1. On the title screen (1 PLAY GONG, 2 PLAY GONG, PASSWORD) hold **A + B + Select + Up + Left** on controller 1. Press them all at nearly the same time.
2. SOUND 00 appears. **Up** and **Down** change the number, **B** plays, **A** stops.

Confirmed in the emulator: SOUND 00 appears. The buttons in it come from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $BF00, RESET $FFE0, IRQ $BF00.

Status: **from code; run in MesenCE.**

Buttons: `$AA`/`$AB` held, `$AC`/`$AD` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 4 $9355: `$AA` = $EA jumps to the sound test at $937E.

Seen in MesenCE (26 December 2026): the menu was replaced by SOUND 00.
