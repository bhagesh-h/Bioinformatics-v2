"""format_code.py FILE.txt : lay out the '%% code' cells of a lesson draft with black, one statement per line.

Lines that begin with % or ! are kept. The meaning of the code does not change (black compares the syntax trees).
"""
import re, subprocess, sys

def layout(code):
    hide = re.sub(r"^([ \t]*)([%!].*)$", r"\1#KEEP#\2", code, flags=re.M)
    out = subprocess.run(["black", "-q", "-l", "110", "-"], input=hide, capture_output=True, text=True)
    if out.returncode: raise SystemExit(out.stderr + code[:300])
    return re.sub(r"# ?KEEP#", "", out.stdout).strip()

if __name__ == "__main__":
    path = sys.argv[1]
    text = open(path).read()
    done = re.sub(r"^%% code\n(.*?)(?=^%% (?:md|code)\n|\Z)", lambda m: "%% code\n" + layout(m.group(1)) + "\n", text, flags=re.S | re.M)
    open(path, "w").write(done)
