# Tecmo World Wrestling (U)

Tecmo World Wrestling (USA).nes

- MD5: c1eb9cf1bff0dda60eb4c279f03107d6
- SHA1: 6d1b84360b9d40dc3e48e197ef792e177aebc5aa
- SHA256: baf7f5735cbb573b7879e84b31089ebff8abc132c00cef0062657ebb4cef0e56

## Secrets

### Sound test

1. On the title, before you press Start, hold **A + B + Select + Up + Left** together.
2. SOUND 00 appears. **Up / Down** change the number, **B** plays it and **A** stops it.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $BF00, RESET $FFE0, IRQ $BF00.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$AA` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Sound test

Bank 4 $9355 `lda $AA; cmp #$EA`.

Seen in MesenCE (2026-12-26): SOUND 00 appears in place of the menu, Up makes it 01.
