# Rolling Thunder (Tengen)

Rolling Thunder (USA) (Unl).nes

- MD5: 94f0384693f68ea7971648907365a571
- SHA1: a6f673f0eef61900527a8925e24544c1a447f2f6
- SHA256: efc60a75910efdc85288a3d8109b7fe2c541a6ffa2e313d8826053d6881ca177

## Secrets

### 5 continues instead of 3

You need two controllers.

1. On the title menu hold **Up + B** on controller 1 and **Up + A** on controller 2.
2. Press **Start** on controller 1.

Confirmed: tried in the emulator.

### Passwords

1. On the title menu choose PASSWORD.
2. **Up** and **Down** change a digit, **Left** and **Right** move.
3. Press **A**. (**B** goes back.)

| Stage | First story | Second story |
|---|---|---|
| 1 | 7567651 | 6692956 |
| 2 | 4023399 | 4516110 |
| 3 | 6426099 | 6396857 |
| 4 | 3009912 | 4249741 |
| 5 | 1450064 | 6916079 |
| 6 | 8511502 | 7236972 |
| 7 | 6609809 | 8774494 |
| 8 | 6127306 | 2205789 |
| 9 | 3495242 | 6252184 |
| 10 | 6765136 | 6983701 |

Confirmed: tried in the emulator. All 20 were tried.

## Technical details

Mapper 64, 8x16K PRG, 16x8K CHR. NMI $FA5E, RESET $FE80, IRQ $DED6.
Status: **from code; the title screen code was run in MesenCE.**

Pad routine: bank 7 $F6EF. Held buttons in $22/$23, new presses in $2E/$2F (controller 1/2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: 5 continues

On the title menu, hold **Up + B on controller 1** and **Up + A on controller 2**, then press **Start on controller 1**.

The check is at $8F4F: $22 must be exactly $58 and $23 exactly $88. The number of continues ($05C5) becomes 5 instead of 3. It is used at $91DF and $9253.

Seen in MesenCE: `$05C5` is 5 with the code and 3 without it.

### Passwords

There are 20 seven-digit passwords, in a table at bank 1 $93EB.

### Leftover: controller 2 counter

At $FA6B, A and B on controller 2 raise and lower $BE. Nothing else reads $BE, so this has no effect.

### Reset

No warm-boot check that unlocks anything and no reset counter.

Seen in MesenCE (26 December 2026): all 20 passwords were typed. Each gives its stage in `$30` (0-9) and the story in `$AF` (0 or 1), and play begins. The made-up number 1234567 goes back to the title menu.
