# Fire Rock (J) (disk)

Fire Rock (Japan).fds

- MD5: dcfb6d67cf6aead29225c02337ee7c98
- SHA1: b376428412507e36e4cb8c1b98391f4a817c04a3
- SHA256: 3697e426892accdb641db3112ebf610767d077d3f03c7d97b8a641945cc57606

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at file 20 $6F5F. Buttons in `$50`, `$51`, `$52`, `$53`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
