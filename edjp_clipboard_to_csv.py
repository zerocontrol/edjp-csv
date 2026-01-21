from __future__ import annotations

from datetime import datetime
from pathlib import Path
import pandas as pd

# === CONFIG ===
OUTDIR = Path.home() / "Documents" / "DW3" / "Earth2"
OUTDIR.mkdir(parents=True, exist_ok=True)

EXTRA_COLS = [
    "DW3 Region",
    "Earth 2.0 Candidate (YES / MAYBE / NO)",
    "Habitability Notes",
    "Log Entry Link (INARA)",
    "Screenshot Link",
]

def main():
    
    try:
        df = pd.read_clipboard(sep=r"\t", engine="python")
    except Exception as e:
        raise SystemExit(
            "Kunne ikke læse fra clipboard.\n"
            "Husk: EDJP → ELW List → marker rækker → "
            "'Copy Selected to Clipboard (Excel)'\n"
            f"Fejl: {e}"
        )

    if df.empty:
        raise SystemExit("Clipboard indeholder ingen tabeldata.")

    
    df.columns = [c.strip() for c in df.columns]

    
    for col in EXTRA_COLS:
        if col not in df.columns:
            df[col] = ""

    
    ts = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    out = OUTDIR / f"DW3_Earth2_ELW_{ts}.csv"
    df.to_csv(out, index=False, encoding="utf-8")

    print(f"OK! Saved {len(df)} rows to:\n{out}")

if __name__ == "__main__":
    main()
