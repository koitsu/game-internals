# Winter Games (J) (disk)

Winter Games (Japan).fds

- MD5: dc4c2f30f9fa6cc2e7e749a51045deea
- SHA1: 228c8e371189589002610df0fd59126116300bcb
- SHA256: a3ceecd444e06476c6930794e753863c229c24cd17ce37b7b43fa997b130f072

## Secrets

### Erase the world records

The disk keeps the world records. This combination erases them all. You need two controllers.

1. Start the game and wait until it asks for side B.
2. On controller 1 hold **A** and **Up**. On controller 2 hold **B** and **Down**.
3. Put in side B and keep holding all four buttons.
4. Let go when the opening ceremony starts, or when the game has stopped loading.

This changes the disk. The records cannot be brought back.

Confirmed in the emulator: the erasing part of the game runs. The records were already empty there, so no difference could be seen.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **one secret found by reading the code, and tried in the emulator.**

Pad routine: the controllers are read at file 3 $840C, file 4 $B34F. Buttons in `$0364`, `$03EF`, `$0271`, `$034B`, `$0369`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

In `$0271` the bits are reversed: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80. The routine at $83EB (file 4) reads controller 1 when A = 0 and controller 2 when A = 1.

- File 4 $6FE8 loads the records file from side B with the disk BIOS (`jsr E1F8`, LoadFiles). Y is the number of files loaded.
- $701A: if the file does not exist (Y = 0), the records at `$0232` (36 bytes) are cleared and a new file is written.
- $7020: if it exists, controller 1 must be exactly `$11` (A+Up) and controller 2 exactly `$22` (B+Down). Then `$0232` is cleared and the file is written again at $70B3 (`jsr E239`, WriteFile).

Seen in MesenCE (26 December 2026): with the buttons held from the disk change on, $7038 (clear) and $70B3 (write) ran once each. Without them neither ran.
