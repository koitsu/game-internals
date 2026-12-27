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

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $8000, RESET $FFB0, IRQ $8003.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8152, bank 5 $9155. Buttons in `$7B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 0 $8089: "BESTPLAY"

### Version: first release

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $8000, RESET $FFB0, IRQ $8003.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Best Play Pro Yakyuu (Japan) (Rev 1).nes`.
