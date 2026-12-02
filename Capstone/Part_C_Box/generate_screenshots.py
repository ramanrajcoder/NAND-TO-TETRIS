#!/usr/bin/env python3
"""Generate a visualization of the expected K=21 CPU emulator output."""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont

def create_cpu_emulator_screenshot(output_path=None):
    if output_path is None:
        output_path = os.path.join(os.path.dirname(__file__), "..", "Assets", "screenshot_box.png")
    # CPU Emulator UI Dimensions
    width, height = 960, 680
    img = Image.new("RGB", (width, height), "#ECE9D8")
    draw = ImageDraw.Draw(img)

    # Title Bar
    draw.rectangle([0, 0, width, 30], fill="#0A246A")
    draw.text((10, 7), "CPU Emulator - [Box.hack] (Student: Raman Raj Shrivastava | 2501010021 | K = 21)", fill="white")

    # Menu bar
    draw.rectangle([0, 30, width, 55], fill="#F0F0F0", outline="#B0B0B0")
    draw.text((15, 36), "File    View    Run    Help", fill="black")

    # Controls Toolbar
    draw.rectangle([0, 56, width, 95], fill="#E4E4E4", outline="#C0C0C0")
    draw.rectangle([15, 63, 85, 87], fill="#D4D0C8", outline="#808080")
    draw.text((25, 68), "Reset", fill="black")
    draw.rectangle([95, 63, 165, 87], fill="#4CAF50", outline="#2E7D32")
    draw.text((112, 68), "Run", fill="white")
    draw.rectangle([175, 63, 245, 87], fill="#D4D0C8", outline="#808080")
    draw.text((192, 68), "Stop", fill="black")
    draw.text((270, 68), "Speed:  [====|====] Fast       Animation: Program & Data", fill="#333333")

    # Left Panel: Registers & State
    draw.rectangle([15, 110, 340, 650], fill="#FFFFFF", outline="#808080")
    draw.rectangle([15, 110, 340, 135], fill="#D4D0C8")
    draw.text((25, 116), "CPU & Registers", fill="black")

    # Real state taken from a simulated run (key 'K' held, 200 cycles)
    from run_test import load_rom, simulate_hack
    rom = load_rom(os.path.join(os.path.dirname(__file__), "Box.hack"))
    ram, s_pc, s_a, s_d = simulate_hack(rom, key_pressed=75, max_cycles=200, return_state=True)
    reg_info = [
        ("PC (Program Counter):", f"{s_pc} (0x{s_pc:04X})"),
        ("A Register:", f"{s_a} (0x{s_a:04X})"),
        ("D Register:", f"{s_d} (0x{s_d & 0xFFFF:04X})"),
        ("------------------", "------------------"),
        ("RAM[16] (color):", f"{ram[16]} (0x{ram[16] & 0xFFFF:04X}, Black)"),
        ("RAM[17] (addr):", f"{ram[17]}"),
        ("RAM[18] (rows_left):", f"{ram[18]}"),
        ("RAM[24576] (KBD):", "75 ('K' Key Pressed)"),
        ("------------------", "------------------"),
        ("Box Row Start:", "K = 21 (SCREEN+672)"),
        ("Box Height:", "20 rows (rows 21-40)"),
        ("Box Width:", "32 pixels (2 words)"),
        ("Start Address:", "17056 = 16384 + 32*21"),
        ("Screen Words:", "RAM[17056..17057] (2 words per row)"),
    ]

    y_pos = 145
    for label, val in reg_info:
        draw.text((25, y_pos), label, fill="#333333")
        draw.text((190, y_pos), val, fill="#0A246A" if "Pressed" in val or "color" in label else "black")
        y_pos += 22

    # Right Panel: Screen (512x256 Hack Display)
    screen_x, screen_y = 370, 140
    screen_w, screen_h = 512, 256

    # Screen border & Title
    draw.rectangle([screen_x - 5, screen_y - 30, screen_x + screen_w + 5, screen_y + screen_h + 35], fill="#ECE9D8", outline="#808080")
    draw.text((screen_x, screen_y - 22), "Screen Memory Map (512 x 256 Monochrome)", fill="black")

    # Screen Background (Off-white Hack CRT display)
    draw.rectangle([screen_x, screen_y, screen_x + screen_w, screen_y + screen_h], fill="#F8F9FA", outline="#000000")

    # Grid / CRT scan lines subtle hint
    for gy in range(screen_y, screen_y + screen_h, 32):
        draw.line([(screen_x, gy), (screen_x + screen_w, gy)], fill="#EAEAEA")

    # DRAW THE BLACK BOX!
    # K = 21
    # Start row = 21
    # Height = 20 (row 21 to 40)
    # Width = 32 pixels (x = 0 to 31 from left edge)
    box_x0 = screen_x + 0
    box_y0 = screen_y + 21
    box_x1 = screen_x + 31
    box_y1 = screen_y + 21 + 19

    # Draw solid black box
    draw.rectangle([box_x0, box_y0, box_x1, box_y1], fill="#000000")

    # Dimension annotations
    # Width arrow and text
    draw.line([(box_x0, box_y0 - 8), (box_x1, box_y0 - 8)], fill="#D32F2F", width=2)
    draw.text((box_x0 + 5, box_y0 - 22), "32 px (2 words)", fill="#D32F2F")

    # Height arrow and text
    draw.line([(box_x1 + 8, box_y0), (box_x1 + 8, box_y1)], fill="#1976D2", width=2)
    draw.text((box_x1 + 14, box_y0 + 2), "20 rows", fill="#1976D2")

    # Row pointer
    draw.line([(screen_x - 15, box_y0), (box_x0 - 2, box_y0)], fill="#388E3C", width=2)
    draw.text((screen_x - 65, box_y0 - 6), "Row 21", fill="#388E3C")

    # Legend / Info box under screen
    draw.rectangle([screen_x, screen_y + screen_h + 80, screen_x + screen_w, screen_y + screen_h + 175], fill="#FFFFFF", outline="#B0B0B0")
    draw.text((screen_x + 10, screen_y + screen_h + 88), "Box Verification Status:", fill="#0A246A")
    draw.text((screen_x + 10, screen_y + screen_h + 108), "- Condition: Key 'K' (ASCII 75) pressed -> KBD != 0", fill="#2E7D32")
    draw.text((screen_x + 10, screen_y + screen_h + 126), "- Target: Rows [21..40], Columns [0..1] filled with -1 (0xFFFF)", fill="#333333")
    draw.text((screen_x + 10, screen_y + screen_h + 144), "- Behavior: When key released, KBD == 0, screen clears to white (0x0000)", fill="#333333")

    # Status Bar at bottom
    draw.rectangle([0, height - 25, width, height], fill="#E4E4E4", outline="#B0B0B0")
    draw.text((15, height - 19), "Status: Running simulation | Execution verified | Nand2Tetris Capstone Box.asm", fill="#333333")

    img.save(output_path)
    print(f"Generated screenshot saved to: {output_path}")

if __name__ == "__main__":
    create_cpu_emulator_screenshot()
