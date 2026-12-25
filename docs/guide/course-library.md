# Shared code

There is no hidden library. Each lesson shows all of its code, so you can copy a
lesson and it still works. A few helpers appear in many lessons, always in the
setup part:

| Helper | What it does |
|---|---|
| `sh` | runs a command of the shell, shows it, and stops the lesson if it fails |
| `fetch` | downloads one file into the data folder, once, and compares its checksum |
| `fasta` | reads names and sequences from a FASTA file |

What the lessons share are the Docker images: see
[the software environment](software-environment.md).
