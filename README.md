# Dynamic File Compression Utility (HZIP)

## Overview

The Dynamic File Compression Utility is a custom-built file compression and archiving system inspired by ZIP. It uses Huffman Coding, bit-level encoding, and a custom archive format to compress and decompress multiple files efficiently.

This project demonstrates Data Structures, Algorithms, and Systems Programming concepts in a practical real-world implementation.

---

## Features

- Huffman Coding-based Lossless Compression
- Bit-level Encoding and Decoding
- Custom Archive Format (.hzip)
- Multi-file Compression Support
- File Metadata Handling
- Archive Extraction System
- Command Line Interface (CLI)
- Compression Performance Reporting

---

## Tech Stack

- Python
- Data Structures: Heap, Binary Tree, HashMap
- Algorithms: Huffman Coding
- File Handling (Binary + Text)
- CLI (argparse)

---

## Project Architecture

Input Files  
→ Frequency Analysis  
→ Huffman Tree Construction  
→ Code Generation  
→ Bit-level Compression  
→ Archive Packaging (.hzip)  
→ Extraction  
→ Original File Recovery  

---

## How to Run

### Compress
```bash
python cli.py compress -i input_files -o archive.hzip
python cli.py extract -i archive.hzip -o extracted_files
python cli.py info -i archive.hzip
```

---

## Folder Structure
Dynamic-File-Compression-Utility/
│
├── src/
├── input_files/
├── compressed_files/
├── decompressed_files/
├── images/
├── cli.py
├── README.md

---

## DSA Concepts Used

- Huffman Coding
- Binary Trees
- Min Heap (Priority Queue)
- Greedy Algorithm
- HashMaps for frequency mapping

---

## Key Learning Outcomes

- Built a real-world compression system from scratch
- Understood how ZIP-like tools work internally
- Implemented bit-level encoding logic
- Designed custom file archive format
- Built CLI-based developer tool

---

## Sample Output

Compressed: sample_small.txt
Compressed: code_sample.txt

===== ARCHIVE REPORT =====
Files processed: 4
Original size: 152 KB
Archive created: archive.hzip

---

## Author

Built as a DSA + System Design project to demonstrate compression algorithms and low-level file system design.

---