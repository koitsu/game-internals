# The Mutant Virus - Crisis in a Computer World (U)

Mutant Virus, The - Crisis in a Computer World (USA).nes

- MD5: 452e58e8e0d12baaa74c3189fb127c26
- SHA1: 39bb7bb470e10c43d767f488d84a069bb9168d87
- SHA256: 5e6c5849e85385009fec9fe6a6c4ec05aa7511b340848120c5ea107f5a3a8b40

## Secrets

### Start in another level

1. On the title screen hold **A + B + Select + Up** and press **Start** at the same time.
2. The game begins in another level: a larger area with much more virus than the normal first one.

Confirmed: tried in the emulator. Which level it is was not worked out.

The rest of the game was only checked by a script, so other secrets may have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C16B, RESET $C000, IRQ $C16A.

Status: **from code; the main code was run in MesenCE.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $C3C2. Buttons in `$39`, `$2E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden start

On the title screen hold **A + B + Select + Up** (`$E8`): `$3E` becomes 2 and two bits of `$39` are set. $8144 uses `$3E` to choose one of several screens, so you get another level or difficulty. Which one was not worked out.

Seen in MesenCE: hold A + B + Select + Up **and press Start at the same time** on the title. `$3E` becomes 2 and the game begins in another level: a larger area with much more virus than the normal first one. Without Start the four buttons did nothing.

### Other places with more than one button

- bank 7 $C3DB: `lda 39; and #01; beq C3F2; lda 2E; and #20; bne C3EE; lda #01; eor 39`
- bank 7 $ED89: `lda 2E; and #E8; cmp #E8; bne ED95; lda #02; sta 3E; lda #06; bne ED9B` (A + B + Select + Up)

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; see above.
