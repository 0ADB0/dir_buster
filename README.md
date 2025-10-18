# Simple Web Directory Scanner

## Description

This is a Python tool for performing basic web content reconnaissance. The script takes a target URL and a wordlist, then iterates through the wordlist to discover hidden or common directories and files on the web server.

This technique, often called "directory busting" or "content discovery," is a fundamental part of a web application security assessment. The script works by checking the HTTP status code for each path; any response other than `404 (Not Found)` is reported as potentially interesting.

This project combines file I/O (reading the wordlist) with the `requests` library (making HTTP requests).

## Features

* **Wordlist-Based Scanning:** Reads paths from a user-specified wordlist file.
* **Status Code Analysis:** Identifies existing paths by reporting anything that does *not* return a `404` status.
* **Smart URL Handling:** Automatically prefixes `http://` to URLs if no protocol is specified.
* **Graceful Error Handling:** Manages `FileNotFoundError` for the wordlist and network exceptions during the scan.

## How to Use

First, you must have the `requests` library installed:
```bash
pip install requests
To run the script, provide the target URL and the path to your wordlist:

Bash

python dir_buster.py
The script will then prompt you for the required information:

Enter the target URL (e.g., [http://testphp.vulnweb.com](http://testphp.vulnweb.com)): [http://testphp.vulnweb.com](http://testphp.vulnweb.com)
Enter the path to your wordlist (e.g., wordlist.txt): wordlist.txt
Example Usage and Output
[+] Starting scan on: [http://testphp.vulnweb.com](http://testphp.vulnweb.com)
[+] Loaded 8 words from wordlist.txt

--- Results ---
[FOUND] [http://testphp.vulnweb.com/admin](http://testphp.vulnweb.com/admin)  (Status Code: 200)
[FOUND] [http://testphp.vulnweb.com/images](http://testphp.vulnweb.com/images)  (Status Code: 200)
---------------

[+] Scan complete. Found 2 interesting path(s).

Disclaimer

⚠️ For Educational Purposes Only. This tool is intended for learning about web application security. Do NOT use this tool on any website or system without explicit permission from the owner. A safe and legal target for testing this script is testphp.vulnweb.com, which is designed for security testing. Unauthorized scanning is illegal and unethical.