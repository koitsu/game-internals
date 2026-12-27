# Sangokushi (J)

Sangokushi (Japan) (Rev 1).nes

- MD5: a237c24df13d1bf345ff668789b7d485
- SHA1: a4137b69392bfc00e4bffe1676b4230c6331696a
- SHA256: aeb7aa3b2a80117278478007c8002ac65eecc606c4517fb13f99492820947936

Sangokushi (Japan).nes

- MD5: 4453f00f6abfeeb5eeaab805fdac3c8f
- SHA1: 1ca9bf05abf56d0d64a9ae09a14280f8591cd672
- SHA256: e77a1bfb16aa86baafa3a068f51e24283b2fee3143b80f2f61d98e67b9237a3d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C0D6, RESET $C000, IRQ $C140.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C604. Buttons in `$68`, `$69`, `$6E`, `$6F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C0D6, RESET $C000, IRQ $C140.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Sangokushi (Japan) (Rev 1).nes`.
