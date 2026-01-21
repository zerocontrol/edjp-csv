# EDJP Clipboard to CSV – DW3 Helper

A small quality-of-life script for **Distant Worlds 3** explorers.

This tool exports selected **EDJP Earth-like World (ELW)** data directly from your clipboard into a **DW3-ready CSV file**, making it easy to track, annotate and share discoveries during the expedition.

---

## What it does

- Reads tabular data copied from EDJP (Copy Selected to Clipboard – Excel)
- Saves the data as a timestamped CSV file
- Automatically adds extra columns useful for DW3 logging, such as:
  - DW3 region
  - Earth 2.0 candidate (Yes / Maybe / No)
  - Notes
  - Links (INARA, screenshots, etc.)

No mods. No plugins. No game files touched.

---

## Requirements

- Windows
- Python **3.10+** (3.11 recommended)
- EDJP (Elite Dangerous Journal Processor)

Internet access is only required on first run to install dependencies.

---

## How to use

1. Open **EDJP**
2. Go to your **ELW list**
3. Select one or more rows
4. Use **Copy Selected to Clipboard (Excel)**
5. Double-click `run.bat`
6. Your CSV file will be created automatically

---

## Output location

The CSV file is saved to:

Documents/DW3/Earth2/


Each file includes a timestamp in the filename so nothing is overwritten.

---

## First run note

The first run may take a minute while Python dependencies are installed.  
Subsequent runs are near-instant.

---

## What this is (and isn’t)

-  A simple helper script for explorers
-  Clipboard-based only
-  Not a mod
-  Not a plugin
-  Not affiliated with Frontier Developments or EDJP

---

## License

MIT License – free to use, modify and share.  
Use at your own risk.

---

## Why this exists

Built for my own **Distant Worlds 3 – Search for Earth 2** logging workflow,  
shared in case it’s useful to other explorers out in the black.

Fly safe.


