# Family Trainer 1 - Athletic World (J)

Family Trainer 1 - Athletic World (Japan) (Rev 1).nes

- MD5: 52e6873ab2f7533926a1be42daf2c74f
- SHA1: f4782ccae2ede24b52fc7ed5e656f3429a8737e5
- SHA256: a3d6138bb3ee62ed14b96f5f17d379a7dcd403064b5c1804d172371dca455a3c

Family Trainer 1 - Athletic World (Japan).nes

- MD5: 7c7e25a5946da85a8a5eec2de0a13b9e
- SHA1: 7aa03d98e25ecdb3321c8b4acf4565ee60f0ca3c
- SHA256: 4a2d60f661dbb71b41a7677c7c4e18474fb2d8f73ea9750f195cfbf7d56277bc

## Secrets

### Start at any course

1. On the title screen choose the second or third line (ビギナー or エキスパート). A screen for your name opens.
2. As the name enter **はたなかまさこ!!!** (seven letters and three exclamation marks; they fill all ten places). **Select** takes a letter, **A** skips a place.
3. Press **A** until you are at the year **19__**. Enter two digits: the first is the number of rounds that you have already done, the second (**0-4**) is the course where you start.
4. Press **Start**.

The game begins at that course. はたなかまさこ (Hatanaka Masako) looks like the name of a person who worked on the game.

Confirmed: tried in the emulator. Tried with 32: the game began at the third course. In one test the name was entered with the buttons; in the test that started the game, the name and the year were written into the memory by hand.

The American version, [Athletic World](../../usa/a-e/athletic-world.md), does not have this check.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $FB43, RESET $F9C8, IRQ $FFF0.

Status: **read in the code; tried in MesenCE.**

Buttons: `$0314` held, `$0315` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- When Start leaves the name screen, bank 0 $8AC7 calls $8BD8. It compares the name `$05EB`-`$05F4` with 29 1F 24 15 2E 1A 19 84 84 84 at $8BF7. The letters on the screen are in the table at $92DD; 84 is the exclamation mark.
- If it is the same, the two digits of the year (`$05FD`, `$05FE`) go to `$B3` (rounds done) and `$032C` (course).
- Rev 1 was read and run; the same bytes are in the other dump.
