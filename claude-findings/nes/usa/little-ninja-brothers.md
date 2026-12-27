# Little Ninja Brothers (U)

Little Ninja Brothers (USA).nes

- MD5: 4384f11e21ec335d52289a4869113480
- SHA1: 53f4950ed5723214184d9c706651c2bd1bac5b8f
- SHA256: dce05106ac156c41d5dc609c65cdf7b33e860230ddf975d3980a8cb16cae15eb

## Secrets

None found. The game's text contains SOUND TEST MODE, but it is a leftover: no part of the game that we found ever shows it.

This comes from reading the game's code; nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $ED87, RESET $E307, IRQ $EC95.

Status: **scanned automatically; the message SOUND TEST MODE was then traced by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F665. Buttons in `$0130`, `$0131`, `$32`, `$33`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### The words SOUND TEST MODE

The text is at bank 1 $BEA2. It is message 2 of the table at bank 1 $BDAC (3 bytes for each message: attribute, address). Bank 1 $93CE shows the message whose number is in A ($944B reads the table). All callers of $93CE that were found (JSR or JMP) were followed, and none uses number 2:

- $830A, the event scripts: the number comes from the script (command $1x, next byte). All 67 scripts of the table at bank 2 $B51A were searched for an even $1x followed by 02; there is none.
- $986B: number $E9.
- $9E54: no caller found. $9E64: its callers use 0, 3, 4, 5, 6, 8, 9, $0A, $0B, $0C.
- $A296: $3B, $3C or $3D.
- $A643: $31 or $32.
- $AF6F: the table at $AF72 (`03 05 06 08 07 09 0A 01`).
- $B7B1: $0E and $0F. Its second entry at bank 1 $8042 has no caller; far calls (routine $EC29) use the word table at bank 1 $8000, which does not contain it.

So the text is an unused leftover. A jump that is calculated in another way was not seen, but cannot be ruled out completely. No sound test routine was looked for behind it.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET, SOUND TEST, TEST MODE. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
