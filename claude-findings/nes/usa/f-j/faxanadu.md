# Faxanadu (U) (PRG1)

Faxanadu (USA) (Rev 1).nes

- MD5: bd81721075bba069e1b5b1c66e524b3e
- SHA1: bfb085472127eecbe5d89cd8f35bfdda2b4153be
- SHA256: 9e5f12c5fb7f6aa2b360538038abc682488511293e79b9bd2ef199877a8c6d1d

Faxanadu (USA).nes

- MD5: 2a8a8344c47cf13d94c220dcc7e1ed1a
- SHA1: 2e2b95db2be615cf588f0d758e0f7b1ccd81590a
- SHA256: 0d21b462aa6d608d0058d3cb950789533a687fc7111897d550f652a6773807b7

## Secrets

No secret button code that works and no special password ("mantra") was found. A level select on controller 2 is left in the game, but it cannot be used.

### A strong password

This mantra was not made by the developers; it was built from the rules of the game. You start in a church in the last town with the highest title, strong equipment and 15000 gold. Because everything in the story counts as done, some events may behave oddly.

1. On the mantra screen enter **`Ml??c??,AAA`**. The second letter is a small L.

Confirmed: tried in the emulator.

Both versions of the game gave the same result.

## Technical details

Mapper 1, PRG 16x16K, CHR RAM. NMI `$C999`, RESET `$C913`, IRQ `$C9D5`.
Status: **from code; the example mantra was run in MesenCE, the rest was not.**

Pad routine `$CA35`: raw pad 1 `$16`, pad 2 `$17`, new pad 1 `$19`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no working secret code

No button sequence, no hidden title option, no special mantra.

### 1. Leftover level select on controller 2 (dead code)

`$DF99` (bank 15):

- controller 2 Up = next area, Down = previous area (`$0435`, 0-5, wraps)
- then jumps to `$DADC`, which loads that area from its first screen

The code before it ends in a `jmp`, and no call, jump or pointer to `$DF99` was found in any bank.
It looks like a developer tool that was cut off from the game. It cannot be reached with the
controllers; it would need a ROM patch.

### 2. Mantras (passwords)

Check `$95E9`, encoder `$9742`, checksum `$9894` (bank 12). Mantras hold real game state and are only
protected by a one-byte sum and a length field. There is no comparison with any fixed word.

- 64 letters in order `A-Z a-z 0-9 , ?`, 6 bits each
- byte 0 = value that makes all bytes add up to 0; next 5 bits = number of letters
- town (3 bits), title (4), special items `$042C` (8), quest flags `$042D` (8)
- weapon, armor, shield, magic, item: 1 "have it" bit, then 2/2/2/3/5 bits
- five inventory lists: count, then entries
- rejected: no armor, a magic above 4, item numbers 11, 14, 17 or above 20, too many entries

So any state can be built by hand. `tools/faxanadu_pw.py` does it (and decodes a given mantra).
Example, made by the script and accepted by its copy of the check:

**`Ml??c??,AAA`** (second character is a small L): last town, highest title (15), special items except `$08`, quest flags
`$3F`, equipment number 3 in weapon, armor and shield, and magic 4.

Seen in MesenCE: it is accepted, and the game starts in a church with 45000 experience and 15000 gold. With the last letter changed to B the game answers
"Mantra is in the wrong."

This is a constructed password, not one the developers hid. Setting every quest flag at once may
make some events in the game behave oddly.

### Other checks

| Where | What |
|---|---|
| `$9F8F` (bank 12) | title menu: Select moves between the two choices, Start confirms |
| `$E01E` | Select in the game opens the item menu |
| `$E02B` | Start pauses |
| `$BA65` (bank 14) | Up + B casts magic |
| `$9405` (bank 12) | mantra screen: A enters, B goes back |
| `$DC23` | writes fixed buttons into `$16`/`$19` for a scripted walk |

### Reset

RESET clears RAM and starts the title. Nothing is remembered, no reset trick.

### Version: PRG0

Same result: all 70 uses of the button variables are the same.
