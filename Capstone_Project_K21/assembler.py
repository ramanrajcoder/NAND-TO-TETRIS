#!/usr/bin/env python3
"""Two-pass Hack assembler for the Nand2Tetris Hack platform.

Usage:
    python assembler.py Box.asm
    python assembler.py Add.asm Add.hack

For K=21, the required K mod 3 = 0 feature is implemented:
all labels and variables are written to symbols.txt.
"""
from pathlib import Path
import re
import sys

DEST = {
    "": "000", "M": "001", "D": "010", "MD": "011",
    "A": "100", "AM": "101", "AD": "110", "AMD": "111",
}
JUMP = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111",
}
COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "M": "1110000",
    "!D": "0001101", "!A": "0110001", "!M": "1110001",
    "-D": "0001111", "-A": "0110011", "-M": "1110011",
    "D+1": "0011111", "A+1": "0110111", "M+1": "1110111",
    "D-1": "0001110", "A-1": "0110010", "M-1": "1110010",
    "D+A": "0000010", "D+M": "1000010",
    "D-A": "0010011", "D-M": "1010011",
    "A-D": "0000111", "M-D": "1000111",
    "D&A": "0000000", "D&M": "1000000",
    "D|A": "0010101", "D|M": "1010101",
}

PREDEFINED = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    **{f"R{i}": i for i in range(16)},
    "SCREEN": 16384, "KBD": 24576,
}
SYMBOL_RE = re.compile(r"^[A-Za-z_.$:][A-Za-z0-9_.$:]*$")


def clean_source(path):
    instructions = []
    with path.open("r", encoding="utf-8") as f:
        for line_no, raw in enumerate(f, 1):
            line = raw.split("//", 1)[0].strip()
            if line:
                instructions.append((line_no, line))
    return instructions


def assemble(source_path, output_path):
    source_path = Path(source_path)
    output_path = Path(output_path)
    rows = clean_source(source_path)
    symbols = dict(PREDEFINED)
    labels = {}
    rom = 0

    # Pass 1: collect labels.
    for line_no, line in rows:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1].strip()
            if not SYMBOL_RE.match(label):
                raise ValueError(f"Line {line_no}: invalid label '{line}'")
            if label in labels:
                print(f"Warning: Line {line_no}: label '{label}' is written twice; keeping first address.")
            else:
                labels[label] = rom
                symbols[label] = rom
        else:
            if line.startswith("(") or line.endswith(")"):
                raise ValueError(f"Line {line_no}: malformed label")
            rom += 1

    # Pass 2: translate instructions and allocate variables.
    next_variable = 16
    machine = []
    variables = {}
    for line_no, line in rows:
        if line.startswith("(") and line.endswith(")"):
            continue
        try:
            if line.startswith("@"):
                value = line[1:].strip()
                if value.isdigit():
                    address = int(value)
                else:
                    if not SYMBOL_RE.match(value):
                        raise ValueError("invalid A-instruction symbol")
                    if value not in symbols:
                        symbols[value] = next_variable
                        variables[value] = next_variable
                        next_variable += 1
                    address = symbols[value]
                if not 0 <= address <= 32767:
                    raise ValueError("A-instruction value must be between 0 and 32767")
                machine.append(f"{address:016b}")
            else:
                instruction = line.replace(" ", "")
                if instruction.count("=") > 1 or instruction.count(";") > 1:
                    raise ValueError("malformed C-instruction")
                if "=" in instruction:
                    dest, rest = instruction.split("=", 1)
                else:
                    dest, rest = "", instruction
                if ";" in rest:
                    comp, jump = rest.split(";", 1)
                else:
                    comp, jump = rest, ""
                if dest not in DEST:
                    raise ValueError(f"invalid destination '{dest}'")
                if comp not in COMP:
                    raise ValueError(f"invalid computation '{comp}'")
                if jump not in JUMP:
                    raise ValueError(f"invalid jump '{jump}'")
                machine.append("111" + COMP[comp] + DEST[dest] + JUMP[jump])
        except Exception as exc:
            raise ValueError(f"Line {line_no}: invalid instruction ({exc})") from None

    output_path.write_text("\n".join(machine) + "\n", encoding="utf-8")

    # K=21 => K mod 3 = 0: save every user-defined label and variable.
    symbol_lines = ["# K = 21; K mod 3 = 0", "# Type\tSymbol\tAddress"]
    symbol_lines += [f"LABEL\t{name}\t{address}" for name, address in labels.items()]
    symbol_lines += [f"VARIABLE\t{name}\t{address}" for name, address in variables.items()]
    Path("symbols.txt").write_text("\n".join(symbol_lines) + "\n", encoding="utf-8")
    print(f"Assembly successful: {len(machine)} machine instructions")
    print(f"Machine code: {output_path}")
    print("User labels and variables saved to symbols.txt")


def main():
    if len(sys.argv) not in (2, 3):
        print("Usage: python assembler.py input.asm [output.hack]")
        raise SystemExit(2)
    source = Path(sys.argv[1])
    output = Path(sys.argv[2]) if len(sys.argv) == 3 else source.with_suffix(".hack")
    try:
        assemble(source, output)
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
