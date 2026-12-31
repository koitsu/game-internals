# Minna no Taabou no Nakayoshi Daisakusen (J)

Minna no Taabou no Nakayoshi Daisakusen (Japan) (Rev 1).nes

- MD5: 8e35937c97353c22008d666a5679d781
- SHA1: 98c3d58347a4c6de77ee038d193951a2334ae7aa
- SHA256: 76194fb0bd7b2a704653b405d1eb7cc340ff448a62653e82d38dd65514fef547

Minna no Taabou no Nakayoshi Daisakusen (Japan).nes

- MD5: 5c7eca89c305264d5af6708521585504
- SHA1: 25047ac83bd83390432b48051a1fd7676180d1fc
- SHA256: 03a98632b67bf10c93bf1349d19c4ea7a4f3bb9348c4c7e4693258946615ceb4

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $A4D6, RESET $A4D3, IRQ $A4D9.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $A79B. Buttons in `$A9`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
