# Crayon Shin-chan - Ora to Poi Poi (J)

Crayon Shin-chan - Ora to Poi Poi (Japan) (Datach).nes

- MD5: 66e16cd04bd9b39ac9cd59de9d3d27d2
- SHA1: 3fac825f1acc7d5912338f4ee89e2722cf66ed23
- SHA256: f5f9e4726ae27301d5a5011691065e4b3acc3cf4fe1740672e8219c87c19d57f

Crayon Shin-chan - Ora to Poi Poi (Japan).nes

- MD5: d1b7abd50f9e010cf9cb1b1019629045
- SHA1: a194b3ac9ca499cb4c56ebbb351772a6b310689e
- SHA256: afd326344d99a398397747f94ddf47c2560ab8e0c6a0058bd187591d3e55b90a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 157, 16x16K PRG, no CHR ROM. NMI $C12B, RESET $C001, IRQ $C1B1.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C38F. Buttons in `$85`, `$84`, `$87`, `$86`, `$00`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 16, 8x16K PRG, 16x8K CHR. NMI $C0AC, RESET $C001, IRQ $C13D.

Scanned in the same way. Buttons in `$85`, `$84`, `$87`, `$86`. The addresses can be different from the first ROM.

The addresses above the version sections are those of `Crayon Shin-chan - Ora to Poi Poi (Japan) (Datach).nes`.
