# Famimaga Disk Vol. 4 - Clox (J) (disk)

Famimaga Disk Vol. 4 - Clox (Japan) (Disk Writer).fds

- MD5: f031c8428868ad84c6183f16de2e90f2
- SHA1: 7669cbc31fa9360588d997790acb835e1bc07014
- SHA256: 91e903933fa2eb892fe3f582647782c665a30c8bf2e0efb70e32595100890ba6

## Secrets

No secret was found. The words DEBUG VER are on the disk, but the game never shows them.

Only the question about these words was read by hand; the rest of the game was only checked by a script.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at file 1 $DE0A, file 2 $CE4E. Buttons in `$54`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The words GAME VER and DEBUG VER

They are at $9C60 to $9CEF, the last bytes of the file LOGODATA (loaded to $7020-$9CFF). No program on the disk points there. They look like labels of the makers' own disk tool that were saved along with the file by accident. They cannot be reached.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
