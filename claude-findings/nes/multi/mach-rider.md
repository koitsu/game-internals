# Mach Rider (Japan, USA)

Mach Rider (Japan, USA) (En) (Rev 1).nes

- MD5: aefefec8c936c101f54ab65a898d53d4
- SHA1: 169494288b0424902ec29503229a828a8071e414
- SHA256: 7b7730399634179095479830a3dc1b46ef4af3865db650577d2006c2cc0cc789

Mach Rider (Japan, USA) (En).nes

- MD5: 3634d67bd54c9ef3eb156e4ad2aefdad
- SHA1: 8b9adc43a8143cfe91d757d5d23d75ffb83d97ff
- SHA256: 3fff29a6d9d63f4a9ecd23820d2e250818e1070f67a9ad692433a32ed93151c3

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8070, RESET $8000, IRQ $8147.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $80A3, bank 0 $ABCB. Buttons in `$0186`, `$0187`, `$09`, `$0A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.

### Version: En

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8070, RESET $8000, IRQ $8147.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Mach Rider (Japan, USA) (En) (Rev 1).nes`.
