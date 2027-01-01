# Suikoden - Tenmei no Chikai (J)

Suikoden - Tenmei no Chikai (Japan).nes

- MD5: acb0d7a7328abb44c72d6a1e9b090554
- SHA1: c2dbc57e89c2253ef9a2fdb38befa42430c882bd
- SHA256: 55637dfb9a260e506218a18b4c8ff9d4f68e1108963a568c2ec39a01e1ef3774

## Secrets

### Look at the ground under the units in a battle

1. In a battle, when a unit asks for its orders (ゴメイレイヲ), press **B** to close the list of orders. Let go.
2. Press **B** once more. All units vanish from the map, and you see the ground that they stand on.
3. Press any button: the units are back. Any other button than B in step 2 only brings the orders back.

Tried in the emulator, in a battle between two small armies that we put into the game's memory (not reached by playing).

### The menu of the makers (cannot be opened)

The game still contains a menu of its makers. It would be line 17, DEBUG, of the command list, but the game always shows only 16 lines, and no button brings it up. We made it visible by changing the game in the emulator. It opens a list called かくちょう (extension) with five lines:

- **ふこく** (rich country): gold, food and the other stocks of the province go to their highest values.
- **DC**: looks for mistakes in the game's own data, probably "data check". It only shows something when it finds one.
- **てきたい** (hostility): shows how hostile each of the 11 leaders is.
- **0にん** (0 players): the computer plays on alone.
- **きんこく** (the country Kin): sets the date to the last month of the year 1126.

What the lines do was read in the program. ふこく, 0にん and the list of てきたい were also seen in the emulator.

### Jump to the highest or lowest number

When the game asks for a number and shows the limits, such as (10-250)?:

1. Press **Left** while the cursor is on the first digit: the highest number that is allowed appears.
2. Press **Right** while the cursor is on the last digit: the lowest one appears.

Tried in the emulator by starting only the part of the game that asks for a number, not by playing up to such a question.

### Nothing else

The whole program was searched for the places where it looks at the buttons. There are only ten, and the rest of them are ordinary menus and "press a button". No name that you type is compared with anything. Controller 2 works everywhere just like controller 1.

## Technical details

Mapper 5, 16x16K PRG, 16x8K CHR. NMI $F62D, RESET $F500, IRQ $FF46.

Status: **all places that read the buttons were read in the code, in the script language too; the DEBUG menu was tried in MesenCE with a changed ROM image in memory; the look at the ground was tried in MesenCE in a battle that we set up.**

Pad routine: the controllers are read at bank 15 $F98C. Buttons in `$6E`, `$A6`, `$6F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### The word DEBUG

"17:DEBUG" is the last line of the main command list (pointers at bank 8 $9AAB, list $9D37, mapped at $BD37). The list is used by the game's own script language at bank 8 $861E, $872B and $8759. The list routine is script function $A5FB in that bank. Every caller gives it the list number and a fixed number of lines (`push lines, push list, 8E FB A5 8E F0 00 62 E9 18 C1`). The main list (number 0) has only one caller, at PRG offset $35FA (script function $95B5), and it gives 16 (`8D 10`). The shorter list of a fugitive (number 14 or 15) has 6 lines. So line 17 cannot be shown. The caller still has room for it: it passes the chosen line to the ordinary command call and treats value 17 separately.

Test in MesenCE (26 December 2026), changes in the emulator's memory only: `8D 10` made `8D 11` (PRG offset $35F7 = $11), and the fugitive menu sent to the main one (PRG offsets $212D/$212E = $B5 $95), because the first scenario starts as a fugitive. Page 2 of the list then showed 17:DEBUG; choosing it opened かくちょう, and its first line set the two top values of the province to 9999 and most others to 999 or 100. Without the first change the list ended at 16:ちゅうだん.

In a yes/no question (Y/N) of this game, **Left** is yes and **Right** is no.

"KOEI" at bank 0 $8C3E is the mark of the saved game.

Seen in MesenCE (26 December 2026): the other lines of かくちょう, one run each. DC: back to the command list, nothing changed on the screen. てきたい (written できたい here before): back to the command list, but the picture and most numbers were gone (the table of the leaders was drawn over them). 0にん: the map came and the date went from month 1 to month 2. きんこく: back to the command list, nothing changed on the screen.

### The script language

Most of the program is written in Koei's own script language; [koei/README-script.md](../../koei/README-script.md) explains it, with all its instructions and system functions. In this game:

- 978 routines, 57,976 instructions. They decode from end to end, except four jumps of 3 bytes that can never be reached.
- A routine begins with `jsr $E424`. The handlers are in the tables $EC39 (low) and $ED39 (high), the 32 bit ones in $EE86.
- $EE39 calls the system, with the functions in the table $F900. $C118 calls a routine in another bank.
- 193 of the opcodes and 22 of the system functions are used.

### All places that read the buttons (system function 15)

- Small helpers: $C190 (is any button down), $C19E (which ones), $CC0D (with repeat, for the cursor of all menus), $CE17 (Y/N: Left and Right), $D855 (wait for a button).
- PRG offset $0C8D6 (pages of a list), $13AD5 (the cursor on the battle map, with diagonals), $14E75 (Y/N), $1556B (the look at the ground).
- The callers of $C19E and $CC0D test only A, B and the directions. $00397 is the number that runs until you press A; it is random and does not depend on your timing.
- The only routine that compares two texts ($E308) is never called.

### The look at the ground

Battle orders, PRG offset $121B1: order 19 is the list. If it comes back with -1 (B), order 20 is run: $1554D (bank 10, $B54D). It waits until the buttons are let go and for a new press. If that is exactly B (2), it goes over the 14 x 12 places of the map (`$7BDC`, a unit is there if bits $30 are set) and draws the ground ($8FA3, $8948), waits for a press, and draws the units again ($9151).

Tested with `claude-findings/nes/koei/koeibattle.py SU` in MesenCE (1 January 2027): the records of two regions with five people each were written into memory, the routines at $03172 and $12157 made and ran the battle, and the buttons were pressed on the pad. The first B closes the windows, the second B takes the units away, A brings back exactly the screen from before. A instead of the second B only brings the windows back.

### The number input

Script routine $CC89 (PRG offset $3CC89), called through $CDF4 for questions of the form "text(lowest-highest)?". Left at digit 0 writes the highest number, Right at the last digit the lowest. B gives up. A number outside the limits starts again at zero. Tried in MesenCE with `claude-findings/nes/koei/koeilibtest.py` (31 December 2026). [Bandit Kings](../../usa/a-e/bandit-kings.md) has the same routine.

The saved game, the texts and the portraits are explained in [koei/README-data.md](../../koei/README-data.md).

### The DEBUG menu in the script

PRG offset $0E4C8, texts at $0FB4E. 1: $0E051 (9999 twice, 999 twice, 100 for the rest). 2: $0E099 checks the 49 provinces, 255 people and 11 leaders and prints ＦＯＵＮＤ ＥＲＲＯＲＳ！！ if something is wrong. 3: $0E42D, the 11 values at `$726F`. 4: $0E49D, all 7 places at `$7231` = $FF (no player). 5: $0E4B8, `$71F4` = 1126 and `$71F6` = 11 (the months count from 0).

The American version is [Bandit Kings of Ancient China](../../usa/a-e/bandit-kings.md). Its program is almost the same, with the same look at the ground and the same DEBUG menu.
