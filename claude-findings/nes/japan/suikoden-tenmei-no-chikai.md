# Suikoden - Tenmei no Chikai (J)

Suikoden - Tenmei no Chikai (Japan).nes

- MD5: acb0d7a7328abb44c72d6a1e9b090554
- SHA1: c2dbc57e89c2253ef9a2fdb38befa42430c882bd
- SHA256: 55637dfb9a260e506218a18b4c8ff9d4f68e1108963a568c2ec39a01e1ef3774

## Secrets

No secret that you can use was found.

The game still contains a menu of its makers. It would be line 17, DEBUG, of the command list, but the game always shows only 16 lines. No buttons were found that bring it up. We made it visible by changing the game in the emulator:

- DEBUG opens a list called かくちょう with five lines: ふこく, DC, できたい, 0にん and きんこく.
- ふこく ("rich country") filled the stocks of the province: the two biggest numbers went to 9999 and most of the others to 999 or 100. 0にん ended the month at once. After できたい the screen was partly empty. DC and きんこく showed no change that we could see.

The rest of the game was only checked by a script.

## Technical details

Mapper 5, 16x16K PRG, 16x8K CHR. NMI $F62D, RESET $F500, IRQ $FF46.

Status: **the DEBUG line was read in the code and tried in MesenCE with a changed ROM image in memory; the rest of the game was only scanned automatically.**

Pad routine: the controllers are read at bank 15 $F98C. Buttons in `$6E`, `$A6`, `$6F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

One point was read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG. See the end of this file.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 0 $8C3E: "KOEI"

### The word DEBUG

"17:DEBUG" is the last line of the main command list (pointers at bank 8 $9AAB, list $9D37, mapped at $BD37). The list is used by the game's own script language at bank 8 $861E, $872B and $8759. The list routine is script function $A5FB in that bank. Every caller gives it the list number and a fixed number of lines (`push lines, push list, 8E FB A5 8E F0 00 62 E9 18 C1`). The main list (number 0) has only one caller, at PRG offset $35FA (script function $95B5), and it gives 16 (`8D 10`). The shorter list of a fugitive (number 14 or 15) has 6 lines. So line 17 cannot be shown. The caller still has room for it: it passes the chosen line to the ordinary command call and treats value 17 separately.

Test in MesenCE (26 December 2026), changes in the emulator's memory only: `8D 10` made `8D 11` (PRG offset $35F7 = $11), and the fugitive menu sent to the main one (PRG offsets $212D/$212E = $B5 $95), because the first scenario starts as a fugitive. Page 2 of the list then showed 17:DEBUG; choosing it opened かくちょう, and its first line set the two top values of the province to 9999 and most others to 999 or 100. Without the first change the list ended at 16:ちゅうだん.

In a yes/no question (Y/N) of this game, **Left** is yes and **Right** is no.

"KOEI" at bank 0 $8C3E is the mark of the saved game.

Seen in MesenCE (26 December 2026): the other lines of かくちょう, one run each. DC: back to the command list, nothing changed on the screen. できたい: back to the command list, but the picture and most numbers were gone. 0にん: the map came and the date went from month 1 to month 2. きんこく: back to the command list, nothing changed on the screen.
