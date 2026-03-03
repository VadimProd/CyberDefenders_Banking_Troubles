# Memory Forensics Investigation: Malicious PDF Exploit

## Overview

This project presents a full memory forensics investigation of a compromised Windows system involving a malicious PDF exploit that delivered a Zeus malware variant.

The case study is based on the **"Banking Troubles"** digital forensics challenge from the CyberDefenders platform.  
All analysis, reconstruction and documentation were performed independently as part of practical DFIR skill development.

---

## Scenario

Company X has contacted you to perform forensics work on a recent incident that occurred. One of their employees had received an e-mail from a co-worker that pointed to a PDF file. Upon opening, the employee did not notice anything; however, they recently had unusual activity in their bank account.

The initial theory is that a user received an e-mail, containing an URL leading to a forged PDF document. Opening that document in Acrobat Reader triggers a malicious Javascript that initiates a sequence of actions to take over the victim's system.

Company X was able to obtain a memory image of the employee's virtual machine upon suspected infection and asked you as a security blue team analyst to analyze the virtual memory and provide answers to the questions.

---

## Objectives

- Identify the initial compromise vector  
- Extract and analyze the malicious PDF  
- Reconstruct and deobfuscate embedded JavaScript  
- Analyze exploit mechanism and shellcode  
- Extract and analyze dropped payload  
- Correlate findings with threat intelligence  

---

## Tools Used

- Volatility (memory forensics)
- pdfid / pdf-parser
- scdbg (shellcode analysis)
- IDA Pro (static/dynamic analysis)
- Python (automation & decoding)
- VirusTotal (threat intelligence lookup)

---

## Investigation Highlights

### Initial Access

- Malicious PDF opened in **AcroRd32.exe**
- Exploitation of Adobe Reader vulnerability
- Auto-executed embedded JavaScript

### Exploit Details

- Heap spray technique
- XOR-based shellcode reconstruction
- Exploitation of **CVE-2008-2992**

### Shellcode Behavior

- LoadLibraryA (urlmon.dll)
- URLDownloadToFileA
- WinExec
- Remote payload download (`e.exe`)

### Payload Analysis

- Dropped file: `sdra64.exe`
- Anti-debugging techniques
- Memory allocation and unpacking
- Identified as Zeus Trojan variant 

---

## Repository Structure

Banking_troubles/
- **vol_outputs/** – Contains some vol.py outputs.
- **report/** – Contains the detailed lab report in PDF format, analyzing the malware's behavior and memory artifacts.  
- **scripts/** – Python scripts used for analysis:  
  - `js_xor_decoder.py` – Script for decoding obfuscated JavaScript from malware samples.  
  - `virustotal_lookup.py` – Script for checking file hashes against VirusTotal.
  - `get_shellcode.py` - Script for converting shellcode-bytes to binary file (.bin).
- `README.md` - README.md file.

---

## Notes

This project was conducted in a controlled laboratory environment for educational and professional development purposes.

Malware samples and memory dumps are not included in this repository.
