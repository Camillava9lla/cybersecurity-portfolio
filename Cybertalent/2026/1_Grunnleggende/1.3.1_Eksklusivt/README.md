# 1.3.1 – Eksklusivt

**Category:** Reverse Engineering  
**Points:** 3  
**Tools:** Kali Linux, IDA, Python

## Objective

Reverse engineer the provided executable to identify the password required to complete the challenge.

## Initial Analysis

I initially examined the executable using:

```bash
file eksklusivt
strings eksklusivt
```

The file was identified as a 64-bit, dynamically linked ELF PIE executable for x86-64 Linux. The binary was not stripped.

The strings revealed several interesting elements:

- `main`
- `strcmp`
- `__isoc99_scanf`
- `%63s`

These indicated that the program likely accepted user input and compared it against an expected value.

## Reverse Engineering

I examined the executable using IDA and decompiled the `main()` function.

The decompiled code revealed a loop that decoded 32 bytes using XOR with the hexadecimal key `0x2A`.

The program then accepted user input using `scanf()` and compared it against the decoded value using `strcmp()`.

The underlying logic can be represented as:

```c
for (int i = 0; i < 32; i++) {
    data[i] ^= 0x2A;
}

scanf("%63s", input);
strcmp(input, data);
```

## Solution

The encoded bytes were located in the `.data` section at addresses `0x4040–0x405F`.

<img width="1915" height="1128" alt="ida-data" src="https://github.com/user-attachments/assets/a3f4aea8-087e-4f13-b8a5-690dba71251f" />


I extracted the bytes and used Python to reverse the XOR operation:

```python
decoded = bytes(b ^ 0x2A for b in encoded)
print(decoded.decode())
```

Since XOR is reversible, applying the same key recovered the original password.

I executed the binary:

```bash
./eksklusivt
```

The recovered password was accepted, and the resulting flag was successfully submitted to the scoreboard.

## Flag

[FLAG REDACTED]

---

[Back to overview](../../README.md)
