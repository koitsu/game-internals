# Layla (J)

Layla (Japan).nes

- MD5: 699c56ed2b4d12cf63a145d9395a648a
- SHA1: 81d4b74b7d491e00f69c49819f80293fc5759196
- SHA256: b377b01603baa1a482ad5e948ba246ea8b3a78199e92f7a0e323bf984f068e93

## Secrets

### Secret passwords

1. On the title screen press **Select** to open the password entry.
2. **Right** and **Left** move to another letter. **A** gives the next letter, **B** the one before. The order is 0 to 9, then A to Z.
3. Enter one of the passwords below and press **Start**.

| Password | What you get |
|---|---|
| **ONOMATSUNONAKAJIMA** | A lot of everything, and more life |
| **0123456789ABCDEFGQ** | Many different things, more life, you begin at ASTEROID 3 |
| **AHK0TINAMS1RIALYAL** | 10 instead of 1 at the picture of the gun |
| **MANTOINUMONKUNEKOO** | You begin at ASTEROID 8 |
| **147147147147147147** | A lot of three kinds of things |
| **KAKUSHIKOMANDODAYO** | You begin at ASTEROID 4 ("this is a hidden command" in Japanese) |
| **NUKENINHAVOLGUARD2** | A lot of one thing, and more life |
| **OPUSYONHAIRISDESU0** | An extra (not known which) |
| **CAKEICERINGOKOHRII** | Seven extras: the last number at the top is 7 (not known which) |
| **MUTEKIKAMOSHIRENAI** | A lot of one thing ("may be invincible" in Japanese) |
| **MAHOUTUKAISARINANO** | A lot of one thing |
| **IRUKIBOMOTIHONODNI** | Shows the ending |

The program only shows which numbers are set, not what the things are called. So this list is not exact.

Confirmed: all twelve were tried in the emulator. They set the numbers we expected. The effect of the extras in the game was not tested.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $83FE, RESET $C000, IRQ $8635.

Status: **scanned automatically; the part below that has its own section was then read by hand.** The passwords were run in MesenCE.

Pad routine: the controllers are read at bank 7 $F91B. Buttons in `$12`, `$14`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: fixed passwords

Title screen at bank 2 $A1A7. The check at bank 2 $A5FE to $A6A1 compares the 18 letters with 12 records of 31 bytes from $A811. Bytes 18 to 26 go to `$4D` to `$55`, byte 27 to `$34` (life), 28 to `$045D` and `$7C` (area), 29 to `$0468`, 30 to `$046A`.

- ONOMATSUNONAKAJIMA: `0A 64 32 32 32 32 32 32 05`, life 59.
- AHK0TINAMS1RIALYAL: `$4D` = $0A.
- MANTOINUMONKUNEKOO: area 7.
- 147147147147147147: `$4F`, `$51`, `$53` = $93; the last bytes are $49.
- KAKUSHIKOMANDODAYO: `$4D` = 2, life 41, area 3.
- NUKENINHAVOLGUARD2: `$52` = $C8, life 79, `$0468` = $0F.
- OPUSYONHAIRISDESU0: `$046A` = 1.
- CAKEICERINGOKOHRII: `$0468` = $7F.
- MUTEKIKAMOSHIRENAI: `$54` = $FF. This is where the word MUTEKI comes from.
- 0123456789ABCDEFGQ: `03 1E 05 C8 14 64 0F 02 00`, life 59, area 2.
- MAHOUTUKAISARINANO: `$55` = $FF.
- IRUKIBOMOTIHONODNI: jumps to $A9A8, which looks like the ending.

`$4D` is the number at the picture of the gun at the top of the screen; the others are probably weapons. The last number at the top is the count of bits set in `$0468`.

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: MUTEKI. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

Seen in MesenCE (26 December 2026): three passwords were typed with the controller. ONOMATSUNONAKAJIMA: `$4D`-`$55` = 0A 64 32 32 32 32 32 32 05, then ASTEROID 1. MUTEKIKAMOSHIRENAI: `$4D` = 1, `$54` = $FF, the others 0, then ASTEROID 1. IRUKIBOMOTIHONODNI: the ending text (JIL WAS DESTROYED. CHIMAIRAN WAS TERMINATED ...).

Seen in MesenCE (26 December 2026): the other nine passwords were typed too; all give the values in the list above. 0123456789ABCDEFGQ shows ASTEROID 3, MANTOINUMONKUNEKOO ASTEROID 8 and KAKUSHIKOMANDODAYO ASTEROID 4, each with the words SELECT ASTEROID. AHK0TINAMS1RIALYAL shows 010 at the gun. The last number at the top is 3 with 147147147147147147, 4 with NUKENINHAVOLGUARD2 and 7 with CAKEICERINGOKOHRII.
