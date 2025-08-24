#!/usr/bin/env python3
"""
Celsius ↔ Fahrenheit Converter (single file)
--------------------------------------------
Usage examples:
  python temp_convert.py -c 25       # Celsius to Fahrenheit
  python temp_convert.py -f 77       # Fahrenheit to Celsius
  python temp_convert.py 25C         # Suffix detection
  python temp_convert.py 77F
  python temp_convert.py              # Interactive mode
"""
from __future__ import annotations
import argparse
import re
from typing import Tuple

def c_to_f(c: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return c * 9.0 / 5.0 + 32.0

def f_to_c(f: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return (f - 32.0) * 5.0 / 9.0

def fmt(x: float) -> str:
    """Pretty formatting: strip .0 when integer-like, else 2 decimals."""
    if abs(x - round(x)) < 1e-12:
        return str(int(round(x)))
    return f"{x:.2f}"

def parse_suffix_token(token: str) -> Tuple[str, float] | None:
    """
    Parse tokens like '25C', '77F', '36.6c'.
    Returns ('C' or 'F', value) or None if not matched.
    """
    m = re.fullmatch(r"\s*([+-]?\d+(?:\.\d+)?)\s*([cCfF])\s*", token)
    if not m: 
        return None
    val = float(m.group(1))
    unit = m.group(2).upper()
    return unit, val

def interactive() -> None:
    print("Celsius ↔ Fahrenheit Converter")
    while True:
        try:
            raw = input("Enter value with unit (e.g., 25C or 77F), or 'q' to quit: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!"); return
        if not raw:
            continue
        if raw.lower() in {"q","quit","exit"}:
            print("Bye!"); return
        parsed = parse_suffix_token(raw)
        if not parsed:
            print("Please type like '25C' or '77F'.")
            continue
        unit, value = parsed
        if unit == "C":
            out = c_to_f(value)
            print(f"{fmt(value)}°C = {fmt(out)}°F")
        else:
            out = f_to_c(value)
            print(f"{fmt(value)}°F = {fmt(out)}°C")

def main() -> None:
    p = argparse.ArgumentParser(description="Convert between Celsius and Fahrenheit.")
    g = p.add_mutually_exclusive_group()
    g.add_argument("-c", "--celsius", type=float, help="Value in Celsius to convert to Fahrenheit")
    g.add_argument("-f", "--fahrenheit", type=float, help="Value in Fahrenheit to convert to Celsius")
    p.add_argument("token", nargs="?", help="Optional single token like 25C or 77F")
    args = p.parse_args()

    if args.celsius is not None:
        c = args.celsius
        print(f"{fmt(c)}°C = {fmt(c_to_f(c))}°F")
        return
    if args.fahrenheit is not None:
        f = args.fahrenheit
        print(f"{fmt(f)}°F = {fmt(f_to_c(f))}°C")
        return
    if args.token:
        parsed = parse_suffix_token(args.token)
        if not parsed:
            p.error("Token must look like '25C' or '77F'.")
        unit, value = parsed
        if unit == "C":
            print(f"{fmt(value)}°C = {fmt(c_to_f(value))}°F")
        else:
            print(f"{fmt(value)}°F = {fmt(f_to_c(value))}°C")
        return

    
    interactive()

if __name__ == "__main__":
    main()
