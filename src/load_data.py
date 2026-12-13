import re
from pathlib import Path
import pandas as pd

RAW = Path("data/raw")

def parse_sas_input(sas_path):
    text = Path(sas_path).read_text(errors="ignore")
    # Matches lines like "@17 Q1 $1."  or  "@28 Q5 4.2"
    matches = re.findall(r"@\s*(\d+)\s+(\w+)\s+\$?\s*(\d+)\.", text)
    if not matches:
        raise ValueError("No '@start name width.' entries found in the SAS file.")
    specs = []
    for start, name, width in matches:
        s = int(start) - 1          # SAS is 1-based, pandas is 0-based
        specs.append((name.lower(), s, s + int(width)))
    return specs

def load_yrbs(dat="XXH2025_YRBS_Data.dat", sas="2025XXH-SAS-Input-Program.sas"):
    specs = parse_sas_input(RAW / sas)
    df = pd.read_fwf(
        RAW / dat,
        colspecs=[(s, e) for _, s, e in specs],
        names=[n for n, _, _ in specs],
        header=None,
    )
    return df

if __name__ == "__main__":
    df = load_yrbs()
    print(df.shape)
    print(df.head())
    