"""Offline AArch64 ELF/flat-binary verification with Capstone (no network)."""
import bisect
import struct
import sys
from collections import Counter

sys.path.insert(0, "E:/AIWorkspace/cache/pylibs")
import capstone  # noqa: E402


def parse_elf(path):
    d = open(path, "rb").read()
    assert d[:4] == b"\x7fELF" and d[4] == 2, "need ELF64"
    e_machine = struct.unpack_from("<H", d, 18)[0]
    e_entry = struct.unpack_from("<Q", d, 24)[0]
    e_shoff = struct.unpack_from("<Q", d, 40)[0]
    e_shentsize = struct.unpack_from("<H", d, 58)[0]
    e_shnum = struct.unpack_from("<H", d, 60)[0]
    secs = [
        struct.unpack_from("<IIQQQQIIQQ", d, e_shoff + k * e_shentsize)
        for k in range(e_shnum)
    ]
    # (name, type, flags, addr, offset, size, link, info, align, entsize)
    shstr = secs[struct.unpack_from("<H", d, 62)[0]]
    strtab = d[shstr[4]:shstr[4] + shstr[5]]
    sec_by_name = {}
    for s in secs:
        e = strtab.find(b"\0", s[0])
        sec_by_name[strtab[s[0]:e].decode("utf-8", "replace")] = s
    syms = []
    for s in secs:
        if s[1] == 2:  # SHT_SYMTAB
            strs = secs[s[6]]
            st = d[strs[4]:strs[4] + strs[5]]
            for o in range(s[4], s[4] + s[5], s[9]):
                nm, info, other, shndx, val, sz = struct.unpack_from("<IBBHQQ", d, o)
                e = st.find(b"\0", nm)
                n = st[nm:e].decode("utf-8", "replace")
                if n and shndx > 0:
                    syms.append((val, n, sz))
    syms.sort()
    reloc_sections = {k: v[5] // 24 for k, v in sec_by_name.items()
                      if v[1] in (4, 9) and k.startswith(".rela")}
    return d, e_machine, e_entry, sec_by_name, syms, reloc_sections


def main():
    elf_path, bin_path, base = sys.argv[1], sys.argv[2], int(sys.argv[3], 0)
    _, machine, entry, secs, syms, relocs = parse_elf(elf_path)
    code = open(bin_path, "rb").read()
    md = capstone.Cs(capstone.CS_ARCH_ARM64, capstone.CS_MODE_ARM)
    md.detail = True
    insns = list(md.disasm(code, base))
    groups = Counter()
    fp_by_sym = Counter()
    addrs = [s[0] for s in syms]
    fp_samples = []
    for i in insns:
        gn = [md.group_name(g) for g in i.groups]
        for g in gn:
            groups[g] += 1
        if any(k in gn for k in ("neon", "fparmv8", "fp", "simd")):
            pos = bisect.bisect_right(addrs, i.address) - 1
            sym = syms[pos][1] if pos >= 0 else "?"
            fp_by_sym[sym] += 1
            if len(fp_samples) < 12:
                fp_samples.append((hex(i.address), i.mnemonic, i.op_str, sym))
    print(f"capstone={capstone.__version__}")
    print(f"ELF e_machine={machine} (183=EM_AARCH64), e_entry={hex(entry)}, base={hex(base)}")
    print(f"flat_bin_bytes={len(code)}, instructions={len(insns)}")
    print(f"instruction_groups={dict(groups)}")
    print(f"FP_SIMD_instructions={sum(fp_by_sym.values())}")
    for sym, n in fp_by_sym.most_common(20):
        print(f"  {n:5d}  {sym}")
    if fp_samples:
        print("FP_SIMD_samples:")
        for s in fp_samples:
            print("  ", s)
    print("relocation_sections:", relocs)
    text = secs.get(".text")
    print(".text addr/size:", (hex(text[3]), text[5]) if text else None)


if __name__ == "__main__":
    main()
