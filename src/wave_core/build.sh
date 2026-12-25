#!/usr/bin/env bash
# 构建波形核（aarch64-unknown-none），并在重建后自检。
#
# 已实测可复现（2026-12-25）：
#   rustc 1.100.1 (20ddd0171 2026-11-25)
#   wave_core.bin 6,862 B  sha256 0c4f9226f96b8bb359506529cff3dc89e54d103c66e9c2187603b2e48746d3e9
# 也就是说：同样的源 + 同样的这组 flag，能编出与交付一致的字节。
#
# 关键环境坑（踩过）：
#   1) PATH 必须用 POSIX 形式（/e/...），写 "E:/..." Git Bash 解析不到 → command not found
#   2) ld.lld.exe / rust-objcopy.exe 在 rustlib 的 bin/gcc-ld 子目录里，必须加进 PATH
#   3) 需要 rustup target add aarch64-unknown-none（一次即可）
set -euo pipefail

ROOT="${RUST_ROOT:-/e/AIWorkspace/toolchain}"
export RUSTUP_HOME="$ROOT/rustup"
export CARGO_HOME="$ROOT/cargo"
TOOLBIN="$ROOT/rustup/toolchains/stable-x86_64-pc-windows-gnu/lib/rustlib/x86_64-pc-windows-gnu/bin"
export PATH="$ROOT/cargo/bin:$TOOLBIN:$TOOLBIN/gcc-ld:$PATH"

HERE="$(cd "$(dirname "$0")" && pwd)"
cd "$HERE"

rustup target add aarch64-unknown-none >/dev/null 2>&1 || true

FLAGS="-C relocation-model=pic -C panic=abort \
       -C llvm-args=-vectorize-loops=false -C llvm-args=-vectorize-slp=false -O"

rustc --crate-type=lib --target aarch64-unknown-none --emit=link $FLAGS src/lib.rs -o libwave_core.rlib
rustc --crate-type=lib --target aarch64-unknown-none --emit=obj  $FLAGS src/lib.rs -o wave_core.o
rustc --crate-type=bin --target aarch64-unknown-none --emit=obj  $FLAGS \
      --extern wave_core=libwave_core.rlib src/payload_entry.rs -o payload_entry.o

ld.lld.exe -T link.ld --gc-sections wave_core.o payload_entry.o -o wave_core.elf
rust-objcopy.exe -O binary wave_core.elf wave_core.bin

python tools/disasm_check.py wave_core.elf wave_core.bin 0x5E1A000

echo "---"
echo "flat bin: $(stat -c%s wave_core.bin) B (limit 7114)"
python - <<'PY'
import hashlib
b = open("wave_core.bin", "rb").read()
print("sha256:", hashlib.sha256(b).hexdigest())
PY
