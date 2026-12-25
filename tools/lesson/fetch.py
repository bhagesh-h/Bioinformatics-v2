import time, urllib.error

def open_url(url, tries=4):
    "Open an address. If the server is busy, wait a little and try again."
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "goldstandard-notebook/1.0"}), timeout=120)
        except urllib.error.URLError as e:
            if i == tries - 1 or getattr(e, "code", 500) < 500: raise
            time.sleep(20 * (i + 1))

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while block := fh.read(1 << 20):
            h.update(block)
    return h.hexdigest()

def fetch(folder, name, url, want):
    "Download one file into the open data folder, check it, and note where it came from. want=None: a live database whose file changes with each release."
    dest = DATA / folder / "data" / name
    if dest.exists():
        if want and sha256(dest) != want:
            raise RuntimeError(f"{dest} is on disk but has another checksum")
        print(f"have        {name}  ({dest.stat().st_size/1e6:.1f} MB)")
        return dest
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        part = dest.with_name(dest.name + ".part")
        with open_url(url) as r, open(part, "wb") as out:
            while block := r.read(1 << 20):
                out.write(block)
    except OSError as e:
        if e.errno in (13, 30):
            raise RuntimeError("the data folder is read-only: start with DATA_RW=1 the first time") from None
        raise
    have = sha256(part)
    if want and have != want:
        part.unlink()
        raise RuntimeError(f"{name}: checksum is {have}, expected {want}")
    part.rename(dest)
    with open(DATA / folder / "provenance.tsv", "a") as log:
        log.write(f"{name}\t{dest.stat().st_size}\t{have}\t{url}\t{pd.Timestamp.now():%Y-%m-%d}\n")
    print(f"downloaded  {name}  ({dest.stat().st_size/1e6:.1f} MB)")
    return dest
