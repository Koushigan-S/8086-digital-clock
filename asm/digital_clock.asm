; digital_clock.asm
; 8086 Digital Clock using INT 1Ch (Timer Interrupt)

.model small
.stack 100h
.data
    sec db 0
    min db 0
    hr  db 0
    tickCount dw 0
    msg db 'Time: 00:00:00$'

.code
main proc
    ; Install ISR for INT 1Ch
    cli
    push ds
    mov ax, seg TimerISR
    mov ds, ax
    mov dx, offset TimerISR
    mov ax, 250Ch
    int 21h
    pop ds
    sti

PrintLoop:
    mov ah, 09h
    lea dx, msg
    int 21h
    mov ah, 02h
    mov dl, 13
    int 21h
    mov dl, 10
    int 21h
    jmp PrintLoop
main endp

; -----------------------------
; Timer ISR: Called ~18.2/sec
; -----------------------------
TimerISR proc far
    push ax dx

    inc tickCount
    cmp tickCount, 18
    jb EndISR
    mov tickCount, 0

    ; Increment seconds
    inc sec
    cmp sec, 60
    jb UpdateMsg
    mov sec, 0
    inc min
    cmp min, 60
    jb UpdateMsg
    mov min, 0
    inc hr
    cmp hr, 24
    jb UpdateMsg
    mov hr, 0

UpdateMsg:
    mov al, hr
    call ConvertTwoDigits
    mov msg+6, ah
    mov msg+7, al

    mov al, min
    call ConvertTwoDigits
    mov msg+9, ah
    mov msg+10, al

    mov al, sec
    call ConvertTwoDigits
    mov msg+12, ah
    mov msg+13, al

EndISR:
    pop dx ax
    iret
TimerISR endp

ConvertTwoDigits proc
    aam
    add ax, 3030h
    ret
ConvertTwoDigits endp

end main
