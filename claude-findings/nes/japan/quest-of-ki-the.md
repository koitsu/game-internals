# Quest of Ki, The (J)

Ki no Bouken - The Quest of Ki (Japan).nes

- MD5: 1fe1f3d2766107501233528da3879ba8
- SHA1: 544c9f3ef528d8f365c72464fc80b2f3d7259138
- SHA256: 76722a414255659f48f7bed76ad9f80903739545f092e6c5e60f6e6fb88b8a6d

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

A test menu of the developers with a ROUND SELECT is still in the game, but it was switched off and cannot be reached.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $C107, RESET $C01C, IRQ $C01C.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C173. `$0B` new, `$08` held; `$0F` new and `$0C` held for controller 2.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no working secret codes found

### Leftover: ROUND SELECT, memory editor and no hits

A test menu is still in the ROM, but it cannot be reached. The code just before it is:

    $C2FD  bne $C337
    $C2FF  beq $C32C

One of the two jumps is always taken, so $C301 never runs, and nothing else jumps there. It looks as if the makers added the second
jump to switch the menu off. This is what it would do when you start a game with A+B held:

- $D6FB: a screen with **ROUND SELECT** and **PUSH START BUTTON**. Up and Down choose a round from 0 to 99.
- Start: a memory editor for controller 2 is switched on ($D7A6). It shows an address and its value. Left and Right choose a digit,
  Up and Down change it, A and B go to the next or previous address.
- Start with A held on controller 2: no editor, but nothing hits you while A is held on controller 2 ($E46B).
