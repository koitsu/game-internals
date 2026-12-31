# Nemo - Pajama Hero (J)

Pajama Hero - Nemo (Japan).nes

- MD5: ef20d99f92f8d660af585474b26fc579
- SHA1: 15e8b87eca22e9fedd998e7079cdef471061beb3
- SHA256: fded9ab6e8a83a8a0cf7bebe853b53f7756d0e42bca124a5925ea511a3e052bb

## Secrets

### Dream select

1. Switch the console on and wait for the first title screen.
2. Press **Up, Select, Left, Right, A, A, B**. The words DREAM SELECT appear.
3. Each press of **A** adds 1 to the number of the dream (up to 7).
4. Press **Start** to begin.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F4DB, RESET $F446, IRQ $F9D4.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $F991. `$29` new, `$25` held.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

This is the Japanese version of Little Nemo.

### Secret: dream select

**On the first title after switching on press Up, Select, Left, Right, A, A, B** ($CA0D, list at $CADE). A then adds 1 to the dream number (up
to 7), Start begins.

It is the same code as in the American version (list: 10 04 40 80 01 01 02).

Seen in MesenCE (26 December 2026): with Up, Select, Left, Right, A, A, B the words DREAM SELECT appear. Three more presses of A and Start began a later dream, five began another one.
