# Xevious (J) (disk)

Xevious (Japan) (Disk Writer).fds

- MD5: 2dcbacb387c70c18ed393cbd2808203a
- SHA1: 44182e95b92ab32c4649e53e8a211b3bf9b7870a
- SHA256: a0c0caadb4dad2b9351492fc7d5b0bfe274e2efb9701414a852ef160ee2b274e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $029A, file 0 $0521. Buttons in `$09`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
