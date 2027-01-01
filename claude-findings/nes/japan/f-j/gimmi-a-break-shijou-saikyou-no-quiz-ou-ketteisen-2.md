# Gimmi a Break - Shijou Saikyou no Quiz Ou Ketteisen 2 (J)

Gimmi a Break - Shijou Saikyou no Quiz Ou Ketteisen 2 (Japan).nes

- MD5: e3874108d8c76fd9edacff800219ffbd
- SHA1: 903f55dcb6907f76348dcf9ced99d0ac8b73e186
- SHA256: d0eb41686e9296f05b67b67ef53aca765022c8c25a992b232ff2ca574e1ccb76

## Secrets

### Turn the three wheels again

This one needs the **quiz pad with six buttons** in the expansion port.

In the part of the quiz with the three turning wheels, hold **Select** on controller 1 and press **button 6** of the quiz pad. By the code all three wheels turn again, also those that you have stopped already, so you can go on until you like the result.

Not confirmed: from the code only. We did not play up to the wheels.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C006, RESET $FFB0, IRQ $C003.

Status: **read in the code; one secret found, not tried.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 15 $C808, bank 15 $C87B. Buttons in `$8A`, `$8D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The lists 00 01 04 02 08 03 (bank 4 $A18B) and 00 01 03 02 04 05 (bank 15 $F36C) are used to put players or quiz subjects in order, not to check buttons.

### The wheels

- $C800 reads both controllers and then the quiz pad: bits 2-4 of $4017 after each of two strobes give buttons 1-3 and 4-6. `$AE` is held, `$AD` new.
- Bank 6 $975F, called in every frame of the wheels: if `$8B` (held on controller 1) has $20 (Select) and `$AD` has $20 (button 6), `$0F` becomes 3 and `$DC` 0. `$0F` is the number of wheels that still turn; the same value is set at the beginning ($965D).
- $999F compares the three results `$0A`, `$0B` and `$0C` when all have stopped.
- The first Gimmi a Break does not have this code.
