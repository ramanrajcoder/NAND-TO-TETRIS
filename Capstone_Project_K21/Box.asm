// Capstone: Make the Computer Draw a Box
// Roll number: 2501010021
// Personal number K = 21
// Box: row 21, height 20 rows, width 32 pixels (2 words per row)

(LOOP)
    @KBD
    D=M
    @WHITE
    D;JEQ

// A key is pressed: fill the 20 x 2-word area with black pixels.
(BLACK)
    @17056
    D=A
    @R13
    M=D
    @20
    D=A
    @R14
    M=D
(BLACK_ROW)
    @R13
    A=M
    M=-1
    @R13
    M=M+1
    @R13
    A=M
    M=-1
    @R13
    M=M+1
    @R14
    MD=M-1
    @BLACK_ROW
    D;JGT
    @LOOP
    0;JMP

// No key is pressed: clear the same area to white.
(WHITE)
    @17056
    D=A
    @R13
    M=D
    @20
    D=A
    @R14
    M=D
(WHITE_ROW)
    @R13
    A=M
    M=0
    @R13
    M=M+1
    @R13
    A=M
    M=0
    @R13
    M=M+1
    @R14
    MD=M-1
    @WHITE_ROW
    D;JGT
    @LOOP
    0;JMP
