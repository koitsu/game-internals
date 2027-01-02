# Mahou no Princess Minky Momo - Remember Dream (J)

Mahou no Princess Minky Momo - Remember Dream (Japan).nes

- MD5: 38a1b85316dbf334b331e459b69d6470
- SHA1: 3e2c584210a5859c3d94163d47210fc880ea3bb8
- SHA256: ec7cdf936b81199a74914f234f27b808c6b3799a2627d0b754c3841b9221b051

## Secrets

### A secret password

1. On the password screen enter **おねかいきいて♡** ("please grant my wish").
2. The game starts in front of the house.

It looks as if you then own everything you need, but this was not checked.

Confirmed in the emulator: the password is accepted. What you own then was not looked at.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C017, RESET $C001, IRQ $C50A.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $C4F0, called from $C0ED. Held buttons in `$A1` and `$A2` (controllers 1 and 2), new ones in `$A3` and `$A4`; `$A4` is never used.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret password

Bank 0 $B089 compares the eight-character password in `$04EC` with a fixed one: `04 18 05 01 06 01 13 0F` ($B150, position numbers in the character table). It is accepted without the usual check and sets `$0503` = 1.

With `$0503` set, bank 5 $AD12 no longer asks whether you own the five things it counts, and bank 4 $8063 starts the game as if a password had been used. So it looks like a password for "you have everything". The characters were not turned into letters here.

**The password is おねかいきいて♡** (*onegai kiite*, "please grant my wish"). It was read with the character table of the password screen (first row あ to そ and ♡ = 0 to 15, second row た to ほ and ん from 16 on).

Seen in MesenCE (26 December 2026): it is accepted, `$0503` becomes 1 and the game starts in front of the house. What you own then was not looked at.

The uses of the buttons are ordinary: the title (bank 7 $EC2E to $EC5B), the letters of the password (bank 0 $ADC9 to $AED4), walking and going through doors (bank 4 $838D to $8A3D), the menus (bank 5 $87B9, $ACED, $AD7F), and the small games. Many of them take both controllers together, and no combination is tested. Reset looks at no buttons. $B089 is the only place that compares the password with a fixed one.
