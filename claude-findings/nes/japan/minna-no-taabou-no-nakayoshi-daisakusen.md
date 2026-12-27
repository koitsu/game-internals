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

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $A4D6, RESET $A4D3, IRQ $A4D9.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $A79B. Buttons in `$A9`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $A4D6, RESET $A4D3, IRQ $A4D9.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Minna no Taabou no Nakayoshi Daisakusen (Japan) (Rev 1).nes`.
