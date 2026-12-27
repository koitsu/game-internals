# Pac-Man (J)

Pac-Man (Japan) (En) (Rev 1).nes

- MD5: 80d6e941cdcf78ab9cb2bda462c289b1
- SHA1: 7267ae9357f5ff0c076a037c24af6c2700f7d1b2
- SHA256: 31f1cbd45f465cfdacd1f7f8c6c960472710b3b7f494c513e3ee8a319d07b547

Pac-Man (Japan) (En) (Rev 2).nes

- MD5: b0eb3b79a4e8443ca9e4b8045d4d6cb7
- SHA1: 2d1dcca85da4b791655f98165cf9ad6086f26692
- SHA256: 16686937d27ce2340cdb409c4547381e16b504df1fb49aa8f05ee14a2a63567e

Pac-Man (Japan) (En).nes

- MD5: dab73577e947507d666c30ab28ecb9a1
- SHA1: 64959ec22c24f28c6bd77352e848d091fd983440
- SHA256: 69887e4bbec540e1c1946a0d4b7263fc45c2e1822ce265339bbee3b2c7eb0a3b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C0FA, RESET $C033, IRQ $C167.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C138. Buttons in `$4D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: En, Rev 2

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C0FA, RESET $C033, IRQ $C16A.

The scan gives the same result as for the first ROM.

### Version: En

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C0FA, RESET $C033, IRQ $C167.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Pac-Man (Japan) (En) (Rev 1).nes`.
