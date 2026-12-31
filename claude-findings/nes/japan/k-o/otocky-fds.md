# Otocky (J) (disk)

Otocky (Japan).fds

- MD5: 4b9fd6c37dc7536cbf5f3054ad781aca
- SHA1: 049a440e692caadf8fe25668bb17e55a105b1093
- SHA256: eb0e8ce695ab96b6e8e73038494fd6203682378f5fb85a065865f46585a8bc9e

## Secrets

### Another screen from the title

Choose the third line on the title, hold **A** and press **Start**. By the code another screen opens, probably the one for making music. It may be described in the manual.

Not tried yet: this comes from reading the game's code.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code.** Nothing was run.

Buttons: `$1B`/`$1F` held, `$1E`/`$22` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Title

File 5 $9002 `lda $1B; and #$80`, then $901A.

A + B + Left on controller 2 with all eight buttons on controller 1 makes you safe from hits ($C7D5, `$028A`). A normal controller cannot do that.
