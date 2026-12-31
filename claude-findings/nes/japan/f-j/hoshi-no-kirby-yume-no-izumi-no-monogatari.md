# Hoshi no Kirby - Yume no Izumi no Monogatari (J)

Hoshi no Kirby - Yume no Izumi no Monogatari (Japan).nes

- MD5: b2827f0f8a238d99b7e5b02e4675512e
- SHA1: 63dcab3395ab9d1cf98cc93bfc872c29fca6e6f3
- SHA256: 33931bdfb809b5c654932e249de0930dd4074fd2dfc776798cb3cb89f50eb9a4

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The word DEBUG in the game belongs to the credits: it names the people who tested the game.

## Technical details

Mapper 4, 32x16K PRG, 32x8K CHR. NMI $C341, RESET $FFF0, IRQ $0029.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 23 $AB54, bank 31 $C310. Buttons in `$13`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The word DEBUG

"HALKEN DEBUGGERS" and "NINTENDO" at bank 9 $BFC3 are lines of the credits.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
