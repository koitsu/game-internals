# Final Command - Akai Yousai (J) (disk)

Final Command - Akai Yousai (Japan).fds

- MD5: 31559f43a673a178b2f9498f7ddefc79
- SHA1: c8a2ee105571d0dcc3099f9a96db93f41b31bf5a
- SHA256: 4c93bc5bb80e0904931367ca2f883f3cf4be5d8df1e8d2797a6443f0f968cce8

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at file 5 $DF6C. Buttons in `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The odd places are ordinary comparisons, not buttons or names.
