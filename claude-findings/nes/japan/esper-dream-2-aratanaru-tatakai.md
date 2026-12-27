# Esper Dream 2 - Aratanaru Tatakai (J)

Esper Dream 2 - Aratanaru Tatakai (Japan).nes

- MD5: ba7b0a34a460f5846a1537fb12a91a07
- SHA1: dc527dce96af9f19ba26cb3038f28217ce67e942
- SHA256: efa09f5498fa77b5e1f598920c9e7ecba7fdcc302e927244f433fa36a4d9e732

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 26, 16x16K PRG, 16x8K CHR. NMI $E4C5, RESET $E410, IRQ $EABA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $E7DC. Buttons in `$00`, `$01`, `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
