#!/usr/bin/env python3
"""unit_conv - Convert between common measurement units."""
import sys

CONVERSIONS = {
    ("km","mi"): 0.621371, ("mi","km"): 1.60934,
    ("m","ft"): 3.28084, ("ft","m"): 0.3048,
    ("kg","lb"): 2.20462, ("lb","kg"): 0.453592,
    ("c","f"): lambda x: x*9/5+32, ("f","c"): lambda x: (x-32)*5/9,
    ("l","gal"): 0.264172, ("gal","l"): 3.78541,
    ("cm","in"): 0.393701, ("in","cm"): 2.54,
    ("g","oz"): 0.035274, ("oz","g"): 28.3495,
    ("km/h","mph"): 0.621371, ("mph","km/h"): 1.60934,
}

def convert(val, fr, to):
    key = (fr.lower(), to.lower())
    if key not in CONVERSIONS: raise ValueError(f"Unknown: {fr} → {to}")
    c = CONVERSIONS[key]
    return c(val) if callable(c) else val * c

if __name__ == "__main__":
    if len(sys.argv) < 4: print("Usage: unit_conv <value> <from> <to>"); sys.exit(1)
    r = convert(float(sys.argv[1]), sys.argv[2], sys.argv[3])
    print(f"{sys.argv[1]} {sys.argv[2]} = {r:.4f} {sys.argv[3]}")
