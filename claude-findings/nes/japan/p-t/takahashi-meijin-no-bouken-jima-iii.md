# Takahashi Meijin no Bouken-jima III (J)

Takahashi Meijin no Bouken-jima III (Japan).nes

- MD5: 15e17e36d6f72345037c74ce219f76a4
- SHA1: 9489253966c64123631c012918a3b7fe52491f6a
- SHA256: d9cbf4362ce643ebcacacb8782f07fdae4364f39e163f99ee2acd087c4d53b10

## Secrets

### Stage select

1. Wait until START is shown on the title screen.
2. Press **Down, Up, Left, Right, B, A, B, A**. These must be the first eight buttons you press.
3. A menu of the stages opens, as in the American version, [Adventure Island III](../../usa/a-e/adventure-island-iii.md).

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E0E3, RESET $FFAE, IRQ $E17F.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $E298. new `$65`, held `$67`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: stage select

On the title screen, once START is showing, press **Down, Up, Left, Right, B, A, B, A** (bank 5 $A60E, table $A622). Only the first eight presses count.
Step `$71` = $0E opens a menu of the stages, as in the American version, [Adventure Island III](../../usa/a-e/adventure-island-iii.md).

Seen in MesenCE (26 December 2026): the menu with 8 stages opens. Pressing Start during the opening shows START at once.
