# The Hunt for Red October (U)

Hunt for Red October, The (USA) (Rev 1).nes

- MD5: bc5a527cec42e8558966bab4749f176a
- SHA1: c27972958be79aae7a7aea0779836f1f473a209e
- SHA256: d727e3b9ac47c304b908d2b7af6bee223af02b2a510fd5c2d74605b8bd954c81

Hunt for Red October, The (USA).nes

- MD5: bfb20ad4cadb9b924c18fb6ffb141014
- SHA1: 04129f5407e239cea3e3aa7594ab27539013f2b5
- SHA256: 2a7f5867315db1766b967195175732fee1f83b97e319656c95fc9cf2562c70c4

## Secrets

None found. A script searched the game's code for unusual button checks, and the places that it found were read. The rest of the code was not read, so there may still be a secret. Nothing was tried in the emulator.

The program still holds a screen to choose one of the seven missions, but no code leads to it.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $EB91, RESET $EAFF, IRQ $EDF7.

Status: **the unusual button checks that the script found were read in the code; no secret found.** Nothing was run.

Buttons: `$47`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 4 $A0D5 is a screen where A chooses one of the seven missions (1 Dock, 2 Ice, 3 First Battle, 4 Trench, 5 Crystal, 6 Tropic, 7 Sabotage) and Start begins. Nothing reaches it: the only jump, `bne $A0D5` at $A0C2, comes right after `bne $A0AE` with the same condition.
