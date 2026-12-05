import argparse
import json
from dataclasses import asdict
from pathlib import Path
from .ultra_eye import detect

def main():
    parser = argparse.ArgumentParser(prog="seven")
    parser.add_argument("command", choices=["detect"])
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    findings = detect(args.path.read_text(encoding="utf-8"))
    print(json.dumps([asdict(f) for f in findings], indent=2))
    return int(bool(findings))
