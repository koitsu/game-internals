# Tantei Jinguuji Saburou - Kiken na Futari - Zenpen (J) (disk)

Tantei Jinguuji Saburou - Kiken na Futari - Zenpen (Japan).fds

- MD5: f5fa6390e45aa7203502eea9d35ee552
- SHA1: ef071edf563e9cb9776b625ed824448c4fcb4862
- SHA256: a7611556254fcaa256fffc4a8415371414df4dd311f4acc44c94f189191a2229

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$28`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Select on the title screen (file 12 $AC22) changes the choice between the two lines.
