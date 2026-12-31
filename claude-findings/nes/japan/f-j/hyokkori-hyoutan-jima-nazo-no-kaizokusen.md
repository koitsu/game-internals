# Hyokkori Hyoutan-jima - Nazo no Kaizokusen (J)

Hyokkori Hyoutan-jima - Nazo no Kaizokusen (Japan).nes

- MD5: b735cf3b1ac5f34e7392ceef8bb4ce41
- SHA1: 5554ba4fa4ff10dfd3116172f6d1cf07eb73d64e
- SHA256: 78aaace92d3ffc334d19c959ea9fdd385105df82f42ebdd7469b710939e7ef07

## Secrets

### Sound test on the password screen

1. On the password screen (あいことば) choose the number of the sound with the first two letters. These letters stand for digits:

| 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| げ | ご | ざ | じ | ず | ぜ | ぞ | だ | ぢ | づ |

2. Press **A on controller 2** to play it. **B on controller 2** stops it.

Do not press A while あ stands in both places, as at the beginning: the game stops and the picture breaks, and only **Reset** helps.

Confirmed: tried in the emulator with げご (1) and ごご (11), and the game also broke there with ああ. The sounds were not listened to, and which numbers are good was not checked.

### Passwords

Down and Up on controller 1 change the letter, Right goes to the next one, and A confirms.

| Password | Start |
|---|---|
| **ぼうしはあかいよ** | chapter 2 |
| **きんのねじはなし** | chapter 3 |
| **らいおんがんばる** | chapter 4 |
| **はらはらどきどき** | chapter 5 |

These are the ordinary passwords: the game shows each one at the start of its chapter.

Confirmed: all four were tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E0E5, RESET $FFD8, IRQ $C0C0.

Status: **read in the code; run in MesenCE.**

Pad routine: the controllers are read at bank 7 $E73F. Buttons in `$26`, `$28`, `$05EA`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 7 $D585: A plays the sound (first letter and 0F) x 10 + second letter - 48, B stops it.
- The four words are at $D63C, 8 letters each. They set `$81` to 16, 2D, 46 or 5E.

Seen in MesenCE (30 December 2026): $27 is controller 2 (new), $28 controller 1. With A on controller 2 $D599 ran, with B $D59F; with A and B on controller 1 neither did. The letters げ to づ are the values $30 to $39. With ああ the number is $D0, far behind the table at $F74A, and the program does not come back. The four words were typed with the controller; the value $40 is the letter ぼ.
