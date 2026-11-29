# FreeDOS / QEMU runtime environment investigation

Date: 2026-11-29  
Scope: ABEL4 runtime validation only

## Repository and CI baseline

- Initial repository baseline: `main` HEAD `ebace8c32b0e5cedb2890dce40cc9a0a3eddaabb`.
- Added workflow `.github/workflows/abel4-freedos-qemu.yml` to validate the Ubuntu 24.04 runner's QEMU installation and retrieve official FreeDOS media.
- First workflow run #1: [46287800569](https://github.com/mx75/gepterv/actions/runs/46287800569), completed/success. It installed `qemu-system-x86`, `mtools`, and `unzip`; the official FreeDOS 1.4 Floppy Edition archive downloaded and extracted successfully.
- The Floppy Edition README establishes that `x86BOOT.img` is an installer boot disk and the accompanying `x86DSK*.img` images contain the OS files. It is an install medium, not a preconfigured Live DOS environment. Therefore it is not the preferred immediate runtime probe medium.
- QEMU CPU model listing includes `486`, `pentium`, and later models. This proves those models are exposed by the installed QEMU binary; it does not yet prove the selected model's FPU behavior is suitable for ABEL4.

## Switched to the official FreeDOS LiveCD

The official FreeDOS download page recommends a PC emulator such as QEMU and states that the LiveCD can be booted to try FreeDOS without installing it. Switched the workflow to `https://download.freedos.org/1.4/FD14-LiveCD.zip`.

- Workflow run #2: [46287929453](https://github.com/mx75/gepterv/actions/runs/46287929453), completed/success. It downloaded and extracted the official archive.
- Archive contents:
  - `FD14BOOT.img`: 1,474,560 bytes
  - `FD14LIVE.iso`: 316,557,312 bytes
  - `readme.txt`: 5,661 bytes
- Archive SHA-256: `2020ff6bb681967fd6eff8f51ad2e5cd5ab4421165948cef4246e4f7fcaf6339`.
- The archive expands to 318,037,533 bytes. Do not upload the 316 MB ISO as a GitHub Actions artifact; it was briefly included in run #2's artifact (294,011,764 bytes compressed), then removed from the workflow artifact list to keep evidence small.
- Workflow run #3: [46288001971](https://github.com/mx75/gepterv/actions/runs/46288001971), completed/success. It repeats the official download/extraction but uploads only the CPU listing, archive listing, file manifest, and SHA-256 (4,234-byte artifact ID `15321086944`).

## Current status and interpretation

- QEMU and FreeDOS LiveCD media are available reproducibly in GitHub Actions.
- The FreeDOS LiveCD has **not yet been booted under QEMU** in this task.
- No ABEL4 input has been run under QEMU. There is no new target support or JEDEC-generation conclusion.
- The previous DOSBox-X outcome remains non-diagnostic for target support because the known-source `ACTLOW` control failed at the same FPU diagnostic.
- Do not use the FreeDOS Floppy Edition as if it were a ready-to-run DOS system; it requires installation from the companion disks.
- Do not repeat the DOSBox-X 386/387 setup. The next step is a separate QEMU/FreeDOS boot probe, first validating that a FreeDOS shell can be reached and the host DATAIO tree is accessible. Then run only the known-source `ACTLOW` control. Repeat `RTEXACT`, `RTSUFFIX`, and `RTUNRES` only if ACTLOW passes beyond the `DEVICE` declaration.

## Next bounded task

Implement a minimal QEMU boot-and-control workflow using the official FreeDOS 1.4 LiveCD and a writable FAT data volume containing a clean DATAIO copy. Capture boot diagnostics and DOS output. Choose a conservative QEMU CPU model with x87 support (start with `486`), but treat the actual ACTLOW control—not the model label—as the compatibility gate. No VISTA binary speculation, order-code research, or target inference from the failed DOSBox-X run.
