# Nishimura Kyoutarou Mystery - Blue Train Satsujin Jiken (J)

Nishimura Kyoutarou Mystery - Blue Train Satsujin Jiken (Japan).nes

- MD5: 7915717564ec638defb3af4ae9be9575
- SHA1: bc6a66652b19bfb83d642772d59b0ba77f99233d
- SHA256: 2c4f771a83ce29137163cdee2513b084d5f8c1422e5503926a18910692068180

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 16, 8x16K PRG, 32x8K CHR. NMI $C138, RESET $C000, IRQ $C210.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E460. Buttons in `$26`, `$2A`, `$28`, `$05A6`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
