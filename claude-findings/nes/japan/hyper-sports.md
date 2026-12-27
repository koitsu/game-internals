# Hyper Sports (J)

Hyper Sports (Japan) (Rev 1).nes

- MD5: 6dbe2629c90911d5ea3423d807dc4352
- SHA1: 46689600cc9c90b8219e435121e58022d9aff2f0
- SHA256: d8c0e6cb51f919d5565e4365c198351b78d91f197ba376b0308caea82df6d0e1

Hyper Sports (Japan).nes

- MD5: b98f22d8d34a92aa9dbeef2cc2f57d5f
- SHA1: f18434a611783e5ccad4715bea1a95b3225031ce
- SHA256: ebbbd1581e2ac1e8aac422470241a451c93d439943394a4aee22b342e92f134f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C059, RESET $C011, IRQ $C0A3.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C18E. Buttons in `$05`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C059, RESET $C011, IRQ $C0A3.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Hyper Sports (Japan) (Rev 1).nes`.
