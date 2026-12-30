#!/usr/bin/env python3
"""
ECUShield Free CLI Identifier — Pure Python (Zero External Dependencies)
Identifies Auto & Heavy-Duty ECU families, Bosch HW/SW/EPK, Siemens/Continental 5WK9,
Denso SW strings, and magic checksum markers with exact hex offsets.

Full interactive web suite (ORI vs MOD Heatmap, Synced Hex Diff, DTC-Wipe Audit,
Version History & Print-Ready PDF Report + Clean OEM-Logic Rework €35-€249):
  https://potecadane.gumroad.com/l/ecushield-rework
  https://potecadane.gumroad.com/l/ecushield-cloud
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

SIGNATURES = [
    ("Bosch MD1CE100/101 (Heavy-Duty AURIX TC299)", 8192, [b"MD1CE100", b"MD1CE101", b"MD1CE"]),
    ("Bosch EDC17CV41-56 (Heavy-Duty TC1797)", 4096, [b"EDC17CV41", b"EDC17CV42", b"EDC17CV54", b"EDC17CV"]),
    ("Bosch EDC7C1/C3/C32/UC31 (MPC5xx BE)", 2048, [b"EDC7UC31", b"EDC7C32", b"EDC7C3", b"EDC7"]),
    ("Continental MCM2/2.1 & ACM2.1 (Actros/OM471)", 4096, [b"MCM2.1", b"ACM2.1", b"MCM2", b"OM471"]),
    ("Cummins CM2150-CM2880 (Heavy-Duty)", 4096, [b"CM2350", b"CM2250", b"CM2150", b"CUMMINS"]),
    ("Delphi ETC3 (DAF / PACCAR MX-11/13)", 3072, [b"ETC3", b"PACCAR"]),
    ("TRW EMS2 / 2.2 / 2.3 / 2.4 (Volvo/Renault)", 4096, [b"EMS2.4", b"EMS2.3", b"EMS2.2", b"TRW EMS"]),
    ("Scania EMS S8 / EMD1", 3072, [b"EMS S8", b"EMD1", b"SCANIA"]),
    ("John Deere Phoenix L14-L34", 4096, [b"PHOENIX", b"JOHN DEERE"]),
    ("CAT ADEM III / IV (A4E4/A5E2)", 3072, [b"ADEM", b"A4E4", b"A5E2"]),
    ("Bosch MD1 / MG1 (AURIX TC277/TC298)", 8192, [b"MD1CS", b"MD1CP", b"MG1CS", b"MG1CP"]),
    ("Bosch EDC17 / MED17 (TriCore TC17xx)", 2048, [b"EDC17", b"MED17", b"MEVD17"]),
    ("Bosch EDC16 (MPC555/562 BE)", 1024, [b"EDC16", bytes.fromhex("FADECAFECAFEAFFE")]),
    ("Bosch MED9.1 / 9.5 (MPC561 BE)", 2048, [b"MED9.1", b"MED9.5", b"MED9"]),
    ("Bosch ME7.x / EDC15 (C167 LE)", 1024, [b"ME7.5", b"ME7.1", b"ME7.", b"EDC15"]),
    ("Continental Simos 12/18/19", 4096, [b"SIMOS18", b"SIMOS 18", b"SIMOS19", b"SIMOS12"]),
    ("Continental SID206-310 / PCR2.1", 4096, [b"SID208", b"SID209", b"SID310", b"PCR2.1", b"5WK9"]),
    ("Delphi DCM3.5/3.7/6.2/7.1", 4096, [b"DCM6.2", b"DCM7.1", b"DCM3.7", b"DCM3.5"]),
    ("Denso SH7058 / RH850", 1024, [bytes.fromhex("5AA5A55A"), b"DENSO", b"89663-"]),
    ("Magneti Marelli MJD 6F3/8F3/9DF", 2048, [b"MJD", b"8F3", b"9DF", b"6F3"]),
]

PATTERNS = [
    ("BOSCH_HW", re.compile(rb"(02[68][01][0-9]{6})")),
    ("BOSCH_SW", re.compile(rb"(103[79][0-9]{6}|10SW[0-9]{6})")),
    ("SIEMENS_HW", re.compile(rb"(?<![0-9A-Z])(5WK9[0-9]{3,5})(?![0-9])")),
    ("OEM_PN", re.compile(rb"(?<![0-9A-Z])([0-9][0-9A-Z]{2}90[67][0-9]{3}[A-Z]{0,3})(?![0-9A-Z])")),
    ("DENSO_SW", re.compile(rb"(89663-[A-Z0-9]{5}|275800-[0-9]{4})")),
]


def scan_binary(path: Path) -> None:
    data = path.read_bytes()
    upper = data.upper()
    size_kb = len(data) // 1024

    print("=" * 64)
    print(f" ECUShield Free CLI Identifier  |  {path.name} ({size_kb} KB)")
    print("=" * 64)

    matched = None
    for name, typ_kb, markers in SIGNATURES:
        for mk in markers:
            pos = upper.find(mk.upper()) if mk.isascii() else data.find(mk)
            if pos >= 0:
                matched = (name, f"0x{pos:06X}", typ_kb)
                break
        if matched:
            break

    if matched:
        print(f"ECU Family   : {matched[0]}")
        print(f"Marker Hit   : {matched[1]} (typical flash: {matched[2]} KB)")
    else:
        print("ECU Family   : Unknown / Generic Binary (needs XDF or A2L)")

    print("\nDetected HW/SW Markers:")
    found_any = False
    for kind, rx in PATTERNS:
        seen = set()
        for m in rx.finditer(data):
            val = m.group(1).decode("latin-1", errors="ignore")
            if val not in seen:
                seen.add(val)
                print(f"  - {kind:10s}: {val} @ 0x{m.start(1):06X}")
                found_any = True
                if len(seen) >= 4:
                    break
    if not found_any:
        print("  (none found)")

    edc16_hits = data.count(bytes.fromhex("FADECAFECAFEAFFE"))
    denso_hits = data.count(bytes.fromhex("5AA5A55A"))
    print("\nChecksum Descriptor Markers:")
    print(f"  - Bosch EDC16/EDC7 FADECAFE..CAFEAFFE : {edc16_hits}")
    print(f"  - Denso SuperH 0x5AA5A55A             : {denso_hits}")
    print("\nNeed full ORI vs MOD Heatmap, Synced Hex Diff, DTC-Wipe Check,")
    print("PDF Audit Certificate or Clean OEM-Logic Rework (€35–€249)?")
    print("  -> https://potecadane.gumroad.com/l/ecushield-rework")
    print("  -> https://potecadane.gumroad.com/l/ecushield-cloud")
    print("=" * 64)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python ecushield_free_scanner.py <firmware.bin>")
        sys.exit(1)
    scan_binary(Path(sys.argv[1]))
