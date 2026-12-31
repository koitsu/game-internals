# Treasure Master (U)

Treasure Master (USA).nes

- MD5: 863fb61a4d6e93b56158bbaa1a297417
- SHA1: ec3b58678d089375113a33aa3ac8c9f9195c0cca
- SHA256: 68c39ee4f38ff3948c2c5a189edbae978b8e30336aa6cac9bc6e61ac09a04b16

## Secrets

No secret that you can use was found, neither a button code nor a password.

There is one special password of 24 characters that unlocks something hidden. But the password itself is not in the cartridge, and it could not be worked out. What it unlocks is not known either.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $07FD, RESET $FF0C, IRQ $FF8F

Status: **from code, not yet run.**

Pad routine: bank 7 $F0EB, controller 1 only. Each button has its own byte with its recent history: A $52, B $51, Select $50, Start $4F, Up $4E, Down $4D, Left $4C, Right $4B. The top bit is the newest reading.

### Result: no button code; a password unlocks hidden code

The program contains two scrambled blocks (bank 0 $B8BA, 114 bytes, and $B92C, 83 bytes). The right 24-character password unscrambles one of them, and the game then runs it.

1. Bank 5 $B0B3 turns the 24 characters into 15 bytes and tests them with a checksum ($FD18). If the test fails, everything is set to 0.
2. If it passes, the 15 bytes grow into a 128-byte key at $0200.
3. The game changes this key while you play. The changes depend on values in $0191-$0194 (bank 0 $8299, tools at bank 5 $B726-$B79A).
4. Bank 7 $FC52 combines the key with a scrambled block and tests the result with another checksum. If it fits, the game jumps into it ($06A5). If neither block fits, it goes on normally ($FCB1).

**The password cannot be worked out from the ROM in practice.** Step 2 uses only the first 8 of the 15 bytes; the others are overwritten ($B128: byte
n + 8 = byte n + a pseudo-random number, whose seed is bytes 0 and 1). That still leaves up to 2^64 keys, and step 3 changes them further in a way that
depends on the route through the game.

So there is a special password, but it is not stored in the ROM. Only the scrambled result is there. I tried to work the key back from the scrambled blocks, ignoring step 3, and found nothing convincing. What the hidden code does is also unknown.

### Leftover: Select + A adds 1 to $F5

Bank 0 $BFA8: while Select is held, a new press of A adds 1 to $F5, the counter that goes down when you lose ($808E), so probably the lives. I found no call or pointer to this routine, so it seems to be switched off.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| bank 0 $80B4 | Down + A | in play, only with $A0 at certain values and at certain spots |
| bank 0 $BEE1 | A, Left, Right | sets three numbers on a screen |
| bank 2 $9784 | Select, Start | menu |
| bank 2 $A16C-$A20F | D-pad, A, B | password entry |
