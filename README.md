# Python Port Scanner

A fast multi-threaded TCP port scanner written in Python.

## Features
- Scans a custom port range
- Multi-threaded (100 workers)
- Service detection
- Banner grabbing (SSH, FTP, HTTP Server header)
- Save results to a file

## Usage
python main.py <host> -p 1-1024 -o results.txt

## Example output
```135/tcp open MSRPC  ```
```445/tcp open SMB  ```
```Time taken: 6.31 seconds```

## Disclaimer
For educational use only. Scan only systems you own or have permission to test.
