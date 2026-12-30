# Best Play Pro Yakyuu (J)

Best Play Pro Yakyuu (Japan) (Rev 1).nes

- MD5: 656081968b652f94de2217eef2c5c949
- SHA1: 73d14b1cf50f9c2cef9cf3a4590f00fc655309d0
- SHA256: 72a53aa267234ea8546335dcd375b6da282f61799f4579aff5b7f1e7a2826e94

Best Play Pro Yakyuu (Japan).nes

- MD5: 2f4d3359fc49e3ec18df7d4fa4ffe17e
- SHA1: 5e94d9d0ccc2c4f0f6636ed443e0b254bfd47018
- SHA256: 5e3c894a74765d27504c3ca86bc93514fb9406c7a9b3d332c0aabcac0d1aa098

## Secrets

### Erase everything

Hold **Select + A** (or **Select + B**) on controller 1 while you switch the console on. All saved data is replaced by the data of a new cartridge. The game does not ask first. Reset is not enough: the console must have been off.

Confirmed: tried in the emulator. (The part of the program that erases was seen running.)

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $8000, RESET $FFB0, IRQ $8003.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$2C`/`$2D` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

$807F `lda $2C; and #$07; cmp #$05` leads to $8099, which copies the first data to $6000-$7FFF. $8032 checks `$02FF`, so this happens only after power-on. The same code was not found in the '90, II and Special versions.

Seen in MesenCE: $8099 ran.
