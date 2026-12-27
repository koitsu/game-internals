# Famicom Tantei Club Part II - Ushiro ni Tatsu Shoujo - Zenpen (J) (disk)

Famicom Tantei Club Part II - Ushiro ni Tatsu Shoujo - Zenpen (Japan).fds

- MD5: d92bcb20c38a46a283f8950723b1f54e
- SHA1: 2ab438c93074649f8b6529d58c08b6d2478089bf
- SHA256: 0d04f5f9a44bf35caf2b66d44b670e4c7f943ca968c8af0a1898475f434b0a26

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$32`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
