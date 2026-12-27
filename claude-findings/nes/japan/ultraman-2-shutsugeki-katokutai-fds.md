# Ultraman 2 - Shutsugeki Katokutai (J) (disk)

Ultraman 2 - Shutsugeki Katokutai (Japan).fds

- MD5: 89d0dda178d5e46b45516ad05cd71813
- SHA1: 944538dc5a063c70be118bcead7bbf3176169c3f
- SHA256: bf192e09e57fa0572e7cf079d7138ad7922585366f4ddee86ae1e595507af8fb

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
