# X-H2S Inject (English summary)

> ## DO NOT USE
>
> **Work in progress, never validated on real hardware. Installing this into a camera will most
> likely brick it (no boot, service return), possibly irreversibly.**
>
> Reading docs, auditing the source and running the PC emulator is fine.
> **Do not** copy any artifact onto an SD card. See **[WARNING.md](WARNING.md)**.

> Repo name `xh2s-inject`: an injection **suite**, not a single feature.
> The first target feature is a live-view **waveform monitor**; the same injection framework is
> meant to carry focus peaking, composition guides, letterbox, an AF decision core and
> desqueeze later (see `docs/04-roadmap.md`).
>
> An **AI-generated** research project: adding in-camera overlays to the
> **Fujifilm X-H2S (firmware Ver.7.30)** via **SD-card RAM-only injection** — no firmware
> flashing, no modification of internal flash.

**Status: current v5 fixed-backdrop G3 FAIL (EMULATOR ONLY; isolated run E pending host CPU <=40%); real hardware NOT tested (never booted on a camera).**
G3 `--patch` is runtime byte injection, not SD-boot verification; AF gate field `0x4940588` writer and four-value ownership remain unproven; external Fix2 (`36000` = `levelsens` 360.00°) is forbidden.
This project does **not** claim "the waveform is displayed on a real X-H2S".

## What it does

The stock X-H2S has no waveform/histogram scope over live view (the same-generation GFX100 II
does; the X-H2S 7.30 image contains no related strings). This project hooks the existing OSD
submit callback and renders our own RGBA canvas through the stock OpenVG upload path:

```
stock OSD submit callback
  H_vg = 0x179f0e8   (stock: ldr x1,[x19,#0xd0])
   └─ replaced with BL 0x9000000 ─► bridge (308 B, historical v5.1 plain value)
        ├─ D-cache clean (canvas range)
        ├─ blr  ─► wave_core (7,114 B historical v4/v5.1 value; current v5 fixed-backdrop core 7,086 B SHA 1681869f…c402, dual bridge SHA f0dcd7fe…500f; no new card image yet, no_std AArch64, 0 FP/SIMD, 0 relocs)
        │            draws dim backdrop / 1 px amber border / density-coloured luma cloud / F-Log2C label
        ├─ write back magic / rc / counters to 0x1B000100
        └─ restore registers, ret to the original next instruction
   └─ stock OpenVG continues to upload x1's canvas to the OSD plane
```

## What was added to the camera (target feature set)

| Feature | State |
|---|---|
| Live-view **waveform monitor** (dim backdrop, 1 px amber border, `#2EFF5A` cloud with Q8 density colouring, Y interpolation, envelope edge brightening, built-in 5x7 F-Log2C label; source also has Parade / vector / RGB-histogram modes; **v4 removed the broadcast IRE graticule and the grid**) | Historical v4/v5.1 experiment loop closed; current v5 fixed-backdrop G3 **FAIL** (`EMULATOR ONLY`, **real device untested**) |
| **On-camera telemetry panel** (hook hits, render rc, format, ctrl, frame counter, version fingerprint) | Payload built (HUD 492 B + bridge 336 B); never run on hardware |
| **Panel gating** (skip rendering via a flag word) | Two prototypes pass in emulator |
| Planned: focus peaking, composition guides, letterbox, AF decision core, fake ISO / IRE reference, desqueeze | Design / prototype only |

See [`docs/04-roadmap.md`](docs/04-roadmap.md).

## Progress (four-stage gate)

| Gate | Result | Evidence |
|---|---|---|
| G1 static (BL encoding, `replaces` rule, no overlap, 0 FP/SIMD, 0 relocs) | **PASS** | `VERIFIED` / host |
| G2 packaging (card < 256 MiB, diff only in declared ranges, byte-exact payload) | **PASS** (probe card 22/0, v4 34/0, v5.1 33/0) | `VERIFIED` / host |
| G3 emulator (hook → bridge → `blr` → core → magic/rc write-back → canvas pixels) | **FAIL** (v5 fixed-backdrop run B/C/D; G3.1 canvas unmatched; `EMULATOR ONLY`, real device untested); historical v4/v5.1 experiment only (execution PASS / render PASS with a one-shot guard) | `VERIFIED-RUN` / fujimod emulator |
| G4 real device (waveform pixels visible in the OSD frame) | **not started — BLOCKED, no hardware** | `未测` / real X-H2S |

**Historical v4/v5.1 experiment scope only** — does not represent the current v5 fixed-backdrop build, whose G3 is FAIL (see `docs/internal/253`, `258`, `264`):

- magic `0xDEADBEEF` written back to `0x1B000100` — payload really executed.
- canvas `sha256 = a1be0ba7…0fca3`, RGB difference **0 / 298,422** vs. the host reference model
  (after adding a one-shot re-entry guard).
- root cause of the earlier 3.70 % residual: the hook fires every frame and re-renders the same
  canvas in place; `0.55^15` fades the backdrop to zero. **(INFERRED — a fit: N=15 iteration equals
  the dumped canvas byte-for-byte and `0.55^15 ≈ 1.27e-4` quantises the backdrop to 0; not a
  call-trace observation.)**
- render rate ≈ 39–40 Hz but **visual** refresh ≈ 1.7 Hz (the display only publishes ~5 frames
  in 3 s) — these are different quantities.

Still `未测` on hardware: `(ctrl>>16)&3` pixel format, OSD stride, OpenVG→OSD mapping,
ownership of the `0x6000000` region.

## Evidence levels (mandatory in this repo)

`VERIFIED-RUN` > `VERIFIED` > `CODE` > `INFERRED` > `未测` > `已证伪` > `CITED`,
each with an explicit scope: `real X-H2S` / `fujimod emulator` / `host` / `community other model`.
A community "VERIFIED" is not this project's `VERIFIED`.

## Legal

No Fujifilm firmware, boot ROM, key material or copyrighted binary is included or distributed.
Flashing is explicitly forbidden by this project (the XP5 bootloader enforces ECDSA P-256
signatures; checksum matches are not signatures). Research/interoperability use on hardware you
own, entirely at your own risk. Not affiliated with or endorsed by FUJIFILM.
See [`DISCLAIMER.md`](DISCLAIMER.md).

## About AI generation

All code, reverse-engineering analysis, documents and gate scripts in this repository were
produced by an AI assistant (WorkBuddy / Claude-family model acting as a senior developer expert)
under the repository owner's direction. The human set the goals, made the decisions, and owns the
hardware. **The AI makes mistakes; this repo keeps its own corrections and falsified claims on
record** — see [`docs/06-history.md`](docs/06-history.md). Verify everything independently.
