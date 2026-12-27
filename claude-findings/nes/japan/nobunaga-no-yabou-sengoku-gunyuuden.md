# Nobunaga no Yabou - Sengoku Gunyuuden (J)

Nobunaga no Yabou - Sengoku Gunyuuden (Japan) (Rev 1).nes

- MD5: 6e36fdf649d61dd164efeab64e244ae4
- SHA1: fd774a649bf590f8baa59ad27a91d7679931d796
- SHA256: 5c97099a37db0c86617e6abe0e368b2eed6b9d6beef8287e42d08754c33363e5

Nobunaga no Yabou - Sengoku Gunyuuden (Japan).nes

- MD5: 8adaa80376cf17ed124e9b56805bf452
- SHA1: 6dc9754f2f20e671f462cf8830036d8d23cf5a2f
- SHA256: 5443eaf056640ebde4b3d79ccd43335affbe055a03e5f6dde813d56dddb6bb4c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 5, 16x16K PRG, 16x8K CHR. NMI $F62D, RESET $F500, IRQ $FF22.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $F989. Buttons in `$6E`, `$A6`, `$6F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 5, 16x16K PRG, 16x8K CHR. NMI $F62D, RESET $F500, IRQ $FF22.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Nobunaga no Yabou - Sengoku Gunyuuden (Japan) (Rev 1).nes`.
