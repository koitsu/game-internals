# Happy Birthday Bugs (J)

Happy Birthday Bugs (Japan).nes

- MD5: 165c2a0b24a8c03d757c2120a3975e1f
- SHA1: 3e706ee7aac17e48763a9849fa13d147574896d9
- SHA256: a62d9c1a16f26882da1a6da424f1985b42132d7a3ac8e1834a1f773a53651a15

## Secrets

No secret was found. The words SOUND MODE are in the game, but nothing shows them.

Only the question about these words was read by hand; the rest of the game was only checked by a script.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $ED9F, RESET $E8C0, IRQ $EC21.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $EC5B. Buttons in `$F5`, `$1C`, `$0446`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The words SOUND MODE

They are message $0A of the table at bank 4 $B1FB ($B2E1, letters +$90). Messages are shown by $B072 and $B774 with the number in the accumulator. All calls use fixed numbers: 0 to 9, $0B, $0C and $0D, never $0A. So the message is left over. No sound mode was found.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND MODE. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
