# Famista '89 - Kaimaku Ban!! (J)

Famista '89 - Kaimaku Ban!! (Japan).nes

- MD5: 52c733942bc7b8bce7e0ccaacba13386
- SHA1: 425ffb883939d754634a9f7d7b3de6621c805fba
- SHA256: c91684a219a51d44036b5a75be6f548635546b313b4c031b20a01eaab1dfe9b3

## Secrets

### Hidden page with names

1. Press **Start** on the title, so that the menu with 1P PLAY appears.
2. Hold **A + B** and press **Start**.

A team photo appears with a few funny names under it, and music plays. **Start** goes back to the title.

Confirmed: tried in the emulator.

### Stop the game and change its memory

This needs a third controller, plugged into the expansion port of the Famicom.

- **Start** on it stops the game and lets it go on again.
- **Select** on it, during a game or in the menus after the title, stops the game too and shows small numbers at the right edge. They are an address in the memory and what is stored there. **Up** and **Down** choose a number, **Left** and **Right** change it, and **A** writes it into the memory.

Partly confirmed: the numbers appeared when the switch in the memory was set by hand. The buttons of the third controller come from reading the code only.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $F06C, RESET $F000, IRQ $F000.

Status: **read in the code; the page with names was seen in MesenCE.**

Buttons: `$09` held, `$0B` new; third controller `$01C5`/`$01C6`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Page with names

7:$F5FA `lda $09 / and #$C0 / cmp #$C0` sets `$21` = $0A; 7:$F6A1 calls the page in bank 3 ($B000). The text is めんばあず おぶ やぐち ぴつかりいず / きつしい / くんちやん / ずんこ.

### Third controller

7:$FA5E reads bit 1 of $4016 into `$01C7`; `$01C5` held, `$01C6` new. 4:$BDB0 (every frame): Start toggles `$0110` (stop); 4:$BDD5: Select toggles `$0111` (numbers) when `$21` is 6 or more. 4:$BDF3 handles the numbers: `$12` cursor, `$10`/`$11` address, `$13` value, A writes at $BEC0.

### Test notes

A+B+Start in the menu gave `$21` = $0B and the photo; Start went back to the title. With `$0111` and `$0110` set to 1 by hand the numbers appeared at the right edge.
