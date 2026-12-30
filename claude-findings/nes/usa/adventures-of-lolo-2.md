# Adventures of Lolo 2 (U)

Adventures of Lolo 2 (USA).nes

- MD5: da9b5dc883a456394ce7b65545ee0952
- SHA1: 6e732ac696bb685f4a14879e32bb27d24759d88c
- SHA256: 90e150a53bc7ecdc078f9be04e8da2038ea9bc2eee0cf80c97dc1b7ff2db3fe3

## Secrets

### Change the buttons

1. On the password screen enter **CSTM**.
2. The screen CUSTOMIZE KEY ASSIGNMENT opens.
3. Choose SHOT or POWER with **Up** and **Down**. Change it with **Left** and **Right**: A, B, or "A B" (either button).
4. Press **Start** to go back to the title. The setting lasts until Reset.

Confirmed: tried in the emulator.

### Four extra Pro rooms

These rooms are not part of the normal game.

1. On the password screen enter **PROA**, **PROB**, **PROC** or **PROD**.
2. A card with "PRO" appears and the room starts. When you clear it, you go back to the title.

Confirmed: tried in the emulator.

### Passwords for all rooms

In room order, five in each row. The last one is room 51:

| | | | | |
|---|---|---|---|---|
| PPHP | PHPK | PQPD | PVPT | PRPJ |
| PBPM | PLPY | PCPZ | PGPG | PZPC |
| PYPL | PMPB | PJPR | PTPV | PDPQ |
| PKPH | HPPP | HHKK | HQKD | HVKT |
| HRKJ | HBKM | HLKY | HCKZ | HGKG |
| HZKC | HYKL | HMKB | HJKR | HTKV |
| HDKQ | HKKH | QPKP | QHDK | QQDD |
| QVDT | QRDJ | QBDM | QLDY | QCDZ |
| QGDG | QZDC | QYDL | QMDB | QJDR |
| QTDV | QDDQ | QKDH | VPDP | VHTK |
| VQTD | | | | |

Confirmed: tried in the emulator. All 51 were tried.

### Good to know

During play **Select** gives up a life and starts the room again.

Confirmed: tried in the emulator.

## Technical details

Mapper 4 (MMC3), PRG 2x16K. NMI $D317, RESET $FFEF.

Status: **from code; both secrets were run in MesenCE.**

Pad routine $D2DF: held `$08` / `$09`, new `$0A` / `$0B` (pad 1 / pad 2). Pad 2 is never used.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Two secrets, both typed on the password screen. $9786 compares the letters with fixed words
before the normal password check.

### Secret 1: password `CSTM` - button settings

Opens a hidden "CUSTOMIZE KEY ASSIGNMENT" screen ($9888).

- Up/Down choose SHOT or POWER; Left/Right set it to A, B, or "A B" (either button).
- Start returns to the title. The settings last until Reset.
- Defaults set at $FFAD: SHOT = A (`$7B`=$80), POWER = A B (`$7C`=$C0).
- `$7B` is used at $A8F0 (shooting), `$7C` at $ABCA (using a power).
- The word is stored at $981E.
- Seen in MesenCE: the screen opens, and SHOT and POWER can be changed.

### Secret 2: passwords `PROA`, `PROB`, `PROC`, `PROD` - four extra Pro rooms

- $9796 checks for `PRO` (stored at $9822). A fourth letter up to D gives room `$78` = letter - $0C,
  so A-D = rooms $35-$38.
- The normal game never gets there: normal passwords stop at room $32, and the ending follows
  room $33. These rooms have their own "PRO" title ($9F7C, chosen at $9F12).
- Each is a single room. Clearing it returns to the title ($9B86).
- Game over in one shows its PRO password ($8B56).
- Seen in MesenCE: all four words show the "PRO" card and start their room (`$78` = $35-$38).

### Hints in the game

The only copies of `CSTM` and `PRO` in the program ROM's letter encoding are the ones used by the
code above. No on-screen text tells the player about them before use. I did not check for words
drawn as pictures.

### Other input checks

- Intro: Start or Select skips it ($D348).
- Title: Up/Down/Select move the cursor, Start chooses ($8523).
- In play: **Select gives up a life and restarts the room** ($A469).
- Reset clears all RAM ($FF83-$FF9C), so there is no Reset trick.

### Normal passwords

$97B0-$97DB: two letters of room number, then a check value (`~room + $11`), rooms $00-$32.
Letters stand for 0-15 in this order: `PHQVRBLCGZYMJTDK`.

The list for the player above was computed from that rule.

Seen in MesenCE (26 December 2026): Select takes a life (5 to 4) and the room starts again.

Seen in MesenCE (26 December 2026): all 51 passwords were typed. Each one gives its room number in `$78` ($00-$32) and that room opens. The made-up words PPHQ and VVTT leave `$78` as it was and the password screen stays.
