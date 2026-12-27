# Seicross (J)

Seicross (Japan) (Rev 1).nes

- MD5: 12931641fb0794346dce71c95777a86b
- SHA1: 11ac6aa4ad7102dbe626514c8693abfe3880925f
- SHA256: e53bac33367762e66447d0736a32b5466957f20b4fcb4838251be16163feb348

Seicross (Japan).nes

- MD5: 4948f589ed732efbbe783a4953caa798
- SHA1: cd16b9ed1324352f43b6534e9c9cb67c87d996b2
- SHA256: b2d274fa404b85673712cde0ea717810ede2e3177ad612ff5213a5733b3fcb4f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 185, 2x16K PRG, 1x8K CHR. NMI $8851, RESET $8000, IRQ $FCF8.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $931F. Buttons in `$AA`, `$0650`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 0 $8223: "ERIKO"

### Version: first release

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8852, RESET $8000, IRQ $FCF9.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Seicross (Japan) (Rev 1).nes`.
