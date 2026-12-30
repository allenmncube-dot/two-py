[README.md](https://github.com/user-attachments/files/36998309/README.md)
# NewRepo# December 2026: Cybersecurity Study Log

Hands-on study and lab work by Allen Mncube.

| Date | Work |
| --- | --- |
| 8 Dec | TryHackMe Advent of Cyber, Day 5 (OSINT) |
| 22 Dec | Installed Kali Linux in VirtualBox |
| 25 Dec | Installed Ubuntu in a virtual machine |
| 28 Dec | Finished the Advent of Cyber 2026 rooms |
| 29 Dec | Built a Kali and Metasploitable2 lab on an isolated internal network and ran a first nmap service scan |
| 30 Dec | Ran a Python script that gets study notes and code from the Gemini API |

## two_ai.py

Asks Gemini to explain a topic or write code, then saves the answer to `notes.txt` for a second review in Claude.

Requires Python, the `google-genai` package and a `GEMINI_API_KEY` environment variable.

```
pip install google-genai
python two_ai.py
```
