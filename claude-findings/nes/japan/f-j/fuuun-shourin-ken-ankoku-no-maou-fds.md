# Fuuun Shourin Ken - Ankoku no Maou (J) (disk)

Fuuun Shourin Ken - Ankoku no Maou (Japan).fds

- MD5: 975a0d27f1b0b104bccf04eef3b7476d
- SHA1: f6767d23869691a38425e8989f141fb1eadd9ff2
- SHA256: 75f7bb7df660ab4ac20ac07a5991cb185850d1c6fb92decda3d45e7258913a84

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at file 0 $628A. Buttons in `$14`, `$10`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
