# ⚡ ECUShield Forensics PRO — Auto & Heavy-Duty ECU Identifier, Checksum & Bad-Tune Audit

![Python 3.10+](https://img.shields.io/badge/Python-3.10+-38bdf8?style=flat-square)
![ECU Families](https://img.shields.io/badge/ECU%20Families-45%2B%20Auto%20%26%20Heavy--Duty-22c55e?style=flat-square)
![Reference Index](https://img.shields.io/badge/Indexed%20Reference%20Library-39.9%20GB%20%7C%2025%2C914%20Files-facc15?style=flat-square)
![License: MIT](https://img.shields.io/badge/Free%20CLI-MIT-f97316?style=flat-square)

Free zero-dependency **ECU Binary Identifier CLI** (`ecushield_free_scanner.py`) + **100% private offline browser scanner** ([**Try Live Online / Offline →**](https://danielpoteca1-ops.github.io/ecushield-forensics/scanner.html)) backed by a **39.9 GB indexed engineering reference library** (**25,914** `.A2L`, `.OLS`, `.DAM`, `.KP`, `.HEX`, `.S19`, `.ODX`, `.BIN` metadata counts — *no proprietary OEM files hosted here*).

---

## 🔍 Try the Free CLI Scanner (Zero Dependencies)

```bash
python ecushield_free_scanner.py your_firmware.bin
```

Instantly detects:
- **ECU Family & Typical Flash Size** (45+ passenger, LCV, truck, tractor & construction ECUs)
- **Bosch HW (`0281`/`0261`), Bosch SW (`1037`/`1039`/`10SW`), Siemens `5WK9`, OEM PN & Denso SW** with **exact hex offsets**
- **Checksum Descriptor Markers** (Bosch EDC16/EDC7 `FADECAFECAFEAFFE`, Denso SuperH `0x5AA5A55A`)

---

## 🚀 Full Commercial Tools & Services (Instant Delivery on Gumroad)

| Product | What You Get | Price | Link |
| :--- | :--- | :--- | :--- |
| **ECUShield Rework Pro** | Full **ECU Forensics PRO** audit (*Confidence %, HW/SW offsets, interactive ORI vs MOD Heatmap, synced Hex/ASCII Diff, DTC-Wipe & partial EGR/DPF/SCR detection, Version History, print-ready PDF report*) + **clean OEM-logic rework** | **€35 – €249** *(car → Euro 6 truck/rig)* | [**Get Rework Pro →**](https://potecadane.gumroad.com/l/ecushield-rework) |
| **ECUShield Cloud** | Automated Checksum + CVN Repair + Auto-Extracted **TunerPro v5 `.XDF`** Semantic Map Pack (`.ZIP` delivery) | **€25 / €49 (5 files) / €99** | [**Get ECUShield Cloud →**](https://potecadane.gumroad.com/l/ecushield-cloud) |
| **AI-Safe B2B SaaS Starter Kit** | Production Node.js 20+ Multi-Tenant Auth, RBAC, **PostgreSQL RLS**, Redis & decoupled Stripe Metered Billing + `AGENTS.md` guardrails for Cursor & Claude Code | **€29 Early-Bird** *(first 10 copies)* | [**Get SaaS Kit →**](https://potecadane.gumroad.com/l/b2b-auth-stripe-kit) |

---

## 🚛 Supported ECU Architecture Reference (Auto & Heavy-Duty)

| Family | Vendor | MCU / Architecture | Typical Flash | Checksum Family |
| :--- | :--- | :--- | :--- | :--- |
| **MD1CE100 / CE101** | Bosch Heavy-Duty | Infineon AURIX TC298/TC299 (LE) | 8 MB | AURIX CRC32 + RSA + CVN |
| **EDC17CV41 / 42 / 54** | Bosch Heavy-Duty | Infineon TriCore TC1797 (LE) | 4 MB | GF(2) CRC32 / ADD32 + CVN |
| **EDC7C1 / C3 / UC31** | Bosch Heavy-Duty | MPC555 / MPC561 / MPC562 (BE) | 512 KB – 2 MB | `FADECAFE -> CAFEAFFE` |
| **MCM2 / 2.1 + ACM2.1** | Continental HD | TriCore TC1796 / TC1797 (LE) | 2 MB – 4 MB | Continental CRC32 |
| **CM2150 – CM2880** | Cummins | MPC5566 / SPC5674 / MPC5777 (BE) | 2 MB – 8 MB | Calterm Block CRC |
| **Delphi ETC3** | Delphi / PACCAR | NXP MPC5566 (BE) | 3 MB | 3 MB Block CRC |
| **TRW EMS2.2 / 2.3 / 2.4** | TRW (Volvo/Renault) | MPC5554 / SPC5674F / SPC5777M | 2 / 4 / 8 MB | Volvo/Renault Subfile CRC |
| **Scania EMS S8 / EMD1** | Scania | MPC5566 (BE) | 3 MB – 4 MB | SOPS / EMS Block CRC |
| **Phoenix L14 – L34** | John Deere | SPC5674F (BE) | 512 KB – 4 MB | Phoenix PLD CRC |
| **ADEM III / IV (A4E4)** | Caterpillar | MPC563 / MPC5566 (BE) | 1 MB – 4 MB | CAT Flash-File CRC |
| **MD1CS / MG1CS** | Bosch | AURIX TC277 / TC298 (LE) | 4 MB – 8 MB | AURIX CRC32 + CVN |
| **EDC17 / MED17** | Bosch | TriCore TC1766–TC1797 (LE) | 1.5 MB – 4 MB | GF(2) CRC32 / ADD32 + CVN |
| **EDC16C8–U34 / CP34** | Bosch | MPC555 / MPC562 (BE) | 1 MB – 2 MB | `FADECAFE -> CAFEAFFE` |
| **Simos 12 / 18 / 19** | Continental | TC1791 / AURIX TC297 (LE) | 4 MB – 8 MB | SBOOT/CBOOT CRC + CVN |
| **SID208–310 / PCR2.1** | Continental | TriCore TC1796 / TC1797 (LE) | 1 MB – 4 MB | SID/PCR Block CRC |
| **DCM3.5 – DCM7.1** | Delphi | MPC5566 / TC1797 / TC277 | 2 MB – 8 MB | Delphi Flash CRC32 |
| **SH7058 / RH850** | Denso | SuperH SH7058 / RH850 | 1 MB – 4 MB | `0x5AA5A55A` Range Sum |
| **MJD 6F3 / 8F3 / 9DF** | Magneti Marelli | MPC563 / MPC5536 / MPC5644 (BE) | 1 MB – 2 MB | Marelli Cal/Micro Sum |

---

## 🛠️ What `ECU Forensics PRO` Catches on Bad Tunes
1. **Blanket DTC Table Zero-Wipes (`ZERO_WIPE`)** — automated crack signatures (Volta/ECUSafe/clones) that blind vital engine fault protection.
2. **Incomplete Aftertreatment / EGR Switches** — partial map edits leaving hidden recirculation, post-injection dilution, or SCR derate active.
3. **Dangerous Rail / Boost Overpressure & Flatline Hacks** — hardware-killing CP1/CP3 rail spikes and unnatural duration/hysteresis flatlines.
4. **Checksum & CVN Brick Risks** — exact sector verification before flashing over OBD or Bench.

---

*Licensed under MIT for `ecushield_free_scanner.py`. Built for authorized automotive diagnostics, calibration research, and workshop quality control.*
