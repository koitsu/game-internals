# Tama & Friends - Sanchoume Daibouken (J) (disk)

Tama & Friends - Sanchoume Daibouken (Japan).fds

- MD5: 1547c76d011f191b3ba98f4576c63dc5
- SHA1: ce1535766986ffc83bda6481f8b3110405bf0f0f
- SHA256: c5e22b72a1289caf960b644de8de55b0a13fea33c740b87b1c48573540b1ae0e

## Secrets

### Next stage

At the end of a stage press **A + Select + Down** all at the same moment. By the code the next stage begins.

Not tried yet: this comes from reading the game's code.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code.** Nothing was run.

Buttons: Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Next stage

File 1 $67E9-$67F9: `$2F` must be $25, `$2D` = `$9A` and no bit of `$99` in `$2C`; then `$3D` = $C0 and `$3E` + 1. What the state $25 looks like was not seen.
