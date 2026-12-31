# Mugen Senshi Valis (J)

Mugen Senshi Valis (Japan).nes

- MD5: a6ada3cdef3842c97d854030ba35a7ef
- SHA1: c6a2f4f31e9d67a00a641fd0f1f34774e09b2b16
- SHA256: e22a239ee04392b45a380d0e157cf349d598ed24414f33a223f41619907ba149

## Secrets

### Another colour for the title

On the title screen press **A**. The bar behind the name of the game gets another colour each time.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C10C, RESET $C000, IRQ $C1EC.

Status: **read in the code; tried in MesenCE.**

Buttons: `$CC` / `$CD` held, `$CF` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Bank 7 $F9F2: A adds 1 to `$05DD` (0-11) and the colours are set again.
- Bank 1 has an older copy of the title screen ($B8E7) that chooses a number from the direction that is held with Start. It is not used: with Start and each of Up and Left nothing was different in the emulator.
