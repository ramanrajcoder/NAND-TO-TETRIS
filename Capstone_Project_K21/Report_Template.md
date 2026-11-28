# CAPSTONE PROJECT REPORT
## Make the Computer Draw a Box

**Student Name:** ______________________________  
**Roll Number:** 2501010021  
**Personal Number (K):** 21  
**Course / Section:** ___________________________  
**Submission Date:** 30 November 2026  

---

## 1. Objective
The objective of this capstone is to integrate the Hack computer hardware, implement a two-pass assembler in Python, and write a Hack assembly program that displays a black rectangle while a keyboard key is pressed and clears it when no key is pressed.

## 2. Personalised Parameters
The last two digits of roll number 2501010021 are 21. Therefore, K = 21.

- K mod 3 = 0. The assembler saves all user-defined labels and variables with their addresses in `symbols.txt`.
- K mod 4 = 1. Width = 16 × (1 + 1) = 32 pixels.
- Starting row = 21.
- Height = 20 rows.
- Starting address = 16384 + (32 × 21) = 17056.
- Each screen row uses 2 words because each word represents 16 pixels.

## 3. Part A — Build the Computer
Describe how the ALU, registers, RAM, program counter and control logic are connected in `CPU.hdl`, `Memory.hdl` and `Computer.hdl`.

**Built-in chips used, if any:** ______________________________

**Test results and screenshots:**
- CPU.tst: [Insert screenshot]
- Memory.tst: [Insert screenshot]
- ComputerAdd.tst: [Insert screenshot]
- ComputerMax.tst: [Insert screenshot]
- ComputerRect.tst: [Insert screenshot]

## 4. Part B — Python Assembler
The assembler uses two passes. In the first pass it removes comments and blank lines, records labels and their ROM addresses, and counts instructions. In the second pass it translates A-instructions and C-instructions into 16-bit binary instructions. New variables are assigned RAM addresses beginning at 16.

The assembler also reports invalid instructions with their source line numbers. For K mod 3 = 0, it writes all user-defined labels and variables and their addresses to `symbols.txt`.

**Testing:** Add.asm, Max.asm, Rect.asm and Pong.asm must be assembled and compared with the official assembler output.

[Insert terminal screenshots and comparison evidence.]

## 5. Part C — Box Program
The program reads the keyboard memory-mapped register at address 24576 (KBD). If a key is pressed, it writes -1 to two consecutive screen words on each of 20 rows. If no key is pressed, it writes 0 to those same words.

The first row begins at address 17056. The program advances by two words per row and repeats for 20 rows. It continuously checks the keyboard.

[Insert CPU Emulator screenshot showing the rectangle.]

## 6. Conclusion
The project demonstrates the relationship between Hack hardware, assembly language, machine code, memory-mapped screen output and keyboard input. The personalised parameters are derived from K = 21.

