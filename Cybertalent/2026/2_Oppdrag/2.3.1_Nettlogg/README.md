# 2.3.1 – Nettlogg

**Category:** Digital Forensics / Malware Analysis  
**Tools:** Kali Linux, SQLite, Volatility 3, GNU Strings, Objdump, Python

## Objective

Investigate a suspected endpoint compromise using collected forensic evidence, identify the likely initial access method and recover the hidden flag.

## Evidence

| File | Description |
|---|---|
| ConsoleHost_history.txt | PowerShell command history |
| places.sqlite | Firefox browsing history |
| mem.raw | Memory dump (approximately 9 GB) |

## PowerShell History Analysis

I started by examining the PowerShell command history.

A suspicious command was identified that downloaded an executable from a GitHub lookalike domain, saved it as `taskmgr.exe` in the temporary directory, executed it and attempted to obtain elevated privileges using `-Verb RunAs`.

The filename impersonated the legitimate Windows Task Manager, which normally resides in `C:\Windows\System32`.

## Browser History Analysis

I examined the Firefox SQLite database to identify how the suspicious command may have originated.

```bash
sqlite3 places.sqlite "SELECT datetime(v.visit_date/1000000,'unixepoch'), p.url, p.title FROM moz_historyvisits v JOIN moz_places p ON p.id=v.place_id ORDER BY v.visit_date;"
```

The browser history revealed a visit to `g1thub[.]com`, displaying a page titled "Human Verification".

This indicated a potential ClickFix attack, where a fake verification page attempts to convince a user to copy and execute a malicious command.

## Memory Analysis

I searched the memory dump for indicators identified during the initial investigation.

```bash
(strings -a mem.raw; strings -a -el mem.raw) |
grep -iE "g1thub|temp.taskmgr\.exe" |
sort | uniq -c | sort -rn
```

Both ASCII and UTF-16LE strings were examined.

The results contained evidence of:

- Suspicious HTML content.
- Clipboard data associated with the lookalike domain.
- PowerShell execution logs.

I then used Volatility 3 to investigate running processes and locate the suspicious executable.

```bash
vol -f mem.raw windows.pstree
vol -f mem.raw windows.filescan
```

The process tree identified `powershell.exe` as the parent process of the suspicious `taskmgr.exe`.

## Malware Extraction

I recovered the executable from the memory dump using Volatility's `windows.dumpfiles` plugin:

```bash
vol -f mem.raw -o dump windows.dumpfiles --virtaddr <address>
```

The recovered file was identified as a 64-bit Windows executable.

The executable was analysed statically and was not executed.

## Static Malware Analysis

I examined the disassembled code using Objdump:

```bash
objdump -d -M intel skadevare.bin
```

The analysis revealed that the program:

- Allocated memory using `VirtualAlloc`.
- Decrypted 38 bytes using a four-byte repeating XOR key.
- Entered an indefinite sleep loop, leaving the decrypted content in memory.

The encrypted data was located at relative virtual address (RVA) `0x9000`, followed immediately by the four-byte XOR key.

## Solution

I used Python to parse the PE section headers, convert the RVA into a raw file offset and extract the encrypted data and XOR key.

The XOR operation was then reversed without executing the malware.

The decryption script is available in [decrypt.py](decrypt.py).

```bash
python3 decrypt.py skadevare.bin
```


<img width="1488" height="458" alt="nettlogg" src="https://github.com/user-attachments/assets/20298c23-16ff-480e-a233-1239cd6a269b" />


*Successful extraction and XOR decryption of the embedded data. The key and flag have been redacted.*

The decrypted content contained the flag.

## Assessment

The collected evidence was consistent with a ClickFix attack involving a fake verification page, PowerShell execution and a malicious executable impersonating Windows Task Manager.

However, the browser visits and observed process execution occurred on different dates. The evidence does not establish that both events belonged to the same execution session.

## Flag

[FLAG REDACTED]

---

[Back to overview](../../README.md)
