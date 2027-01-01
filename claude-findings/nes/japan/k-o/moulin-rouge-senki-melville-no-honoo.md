# Moulin Rouge Senki - Melville no Honoo (J)

Moulin Rouge Senki - Melville no Honoo (Japan).nes

- MD5: 11ffd31de89848f14998fa362ac1f581
- SHA1: 045d479752f989c8bbbd7517a30614bb00ed0aaf
- SHA256: e9a1beebb185344234703fd5476356121d2a6983b916398965e2ad637eace6ee

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FDDA, RESET $FDF3, IRQ $FC8E.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. The names and passwords, if the game has any, were not read for special words. Nothing was run.

Pad routine: the controllers are read at bank 7 $F147. The routine at $F0F4 gives the held buttons in A and the new ones in X; `$A6` keeps the last ones. Both controllers are put together, but Start and Select of controller 2 are left out ($F16E).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

"RAM part test" at bank 7 $D215 is the mark of the save RAM, kept three times.

The routine has nine callers. They are the menus, the texts, the fights and walking on the map; none of them looks for an unusual combination.
