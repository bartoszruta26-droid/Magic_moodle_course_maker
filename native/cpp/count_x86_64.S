.text
.globl mm_count_lf_asm
.type mm_count_lf_asm,@function
mm_count_lf_asm:
    xor %eax,%eax
    test %rsi,%rsi
    je 2f
1:
    cmpb $10,(%rdi)
    sete %dl
    movzbl %dl,%edx
    add %rdx,%rax
    inc %rdi
    dec %rsi
    jne 1b
2:
    ret
.size mm_count_lf_asm, .-mm_count_lf_asm
.section .note.GNU-stack,"",@progbits
