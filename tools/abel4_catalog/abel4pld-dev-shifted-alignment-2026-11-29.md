# ABEL4 .DEV payload shifted-alignment check — 2026-11-29

## Baseline

- Repository: mx75/gepterv, branch main.
- Starting HEAD: edc114a6715b33e240dd841c8f462b24b3a94534.
- Latest Actions state: QEMU/FreeDOS run #6 (46291838314) is completed/failure. Runtime remains paused by project direction.
- Source: apps_extracted/DATAIO/LIB4/ABEL4PLD.DEV (260,862 bytes; blob SHA 4b21d17b52920edb0a9f0c0ca0b6a314f0d5b8e9).

## Method

Extracted the five payloads using the previously validated directory offsets. For ISPGDS14/18/22, used pairwise longest-common-substring dynamic programming and collected non-overlapping exact matching blocks of at least 8 bytes. This detects exact byte sequences even if their positions shift; it does not decode semantics.

## ISPGDS14/18/22

Exact matching blocks (payload-relative offsets):

| Pair | Block lengths and offsets (A → B) |
|---|---|
| 14 → 18 | 18 @ 0→0; 28 @ 19→19; 19 @ 49→49; 92 @ 69→69; 69 @ 162→162; then short matches at 297→298 (22), 320→321 (8), 341→342 (9), 351→352 (8) |
| 14 → 22 | 17 @ 0→0; 17 @ 19→19; 18 @ 49→49; 92 @ 69→69; 69 @ 162→162; short matches at 341→341 (9), 351→351 (8) |
| 18 → 22 | 17 @ 0→0; 17 @ 19→19; 18 @ 49→49; 92 @ 69→69; 90 @ 162→162; then matches at 275→274 (22), 340→339 (24), 365→364 (8), 374→373 (8), 431→430 (8), 475→473 (8), 529→528 (9) |

The long shared blocks are all at identical offsets. A few later shorter regions align with a one- or two-byte shift, but the shifts are not consistent across the full suffix and do not establish a repeated fixed-width record structure. The result is compatible with a substantial common template plus variant-specific data, but the payload semantics and boundaries remain unknown.

## P22V10 vs P22V10GC

Pairwise exact matching blocks of at least 8 bytes found only the 17-byte initial common prefix at offset 0. No substantial internal exact block was shared under this criterion. Thus the earlier observation that the first 14 bytes match is confirmed as a short header similarity, not evidence that the two payloads share the same internal body layout.

## Conclusion

- ISPGDS payloads share long exact internal byte regions; their later regions contain small shifted matches, but no stable repeated row/stride pattern has been demonstrated.
- P22V10 and P22V10GC share only the initial 17-byte block at the chosen exact-match threshold. Treat them as separate opaque payloads for now.
- No byte ranges can responsibly be labelled as pins, terms, product terms, fuses, package metadata, or device identifiers.
- No compiler acceptance, JEDEC output, or manufacturer order-code conclusion follows from this static comparison.

## Next step

Stop the current narrow ISPGDS/P22V10 binary-differential branch unless a new independent reference becomes available. Return to the remaining static ABEL4 evidence: reconcile the 15 unresolved compiler target names against exact .DEV directory entries and BDS/selector records, preserving evidence levels and not promoting mere filename presence to compiler support. Keep QEMU/FreeDOS paused until the user supplies DOS622 environment details.
