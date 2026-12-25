import gzip

def fetch_head(folder, name, url, reads, want):
    "Stream a large FASTQ file, keep only its first reads, and check them (checksum of the uncompressed text)."
    dest = DATA / folder / "data" / name
    if not dest.exists():
        try: dest.parent.mkdir(parents=True, exist_ok=True)
        except OSError as e:
            raise RuntimeError("the data folder is read-only: start with DATA_RW=1 the first time") from None
        part = dest.with_name(dest.name + ".part"); h = hashlib.sha256()
        with open_url(url) as r, gzip.GzipFile(fileobj=r) as src, gzip.open(part, "wb", compresslevel=4) as out:
            for _ in range(reads):
                record = b"".join(src.readline() for _ in range(4)); h.update(record); out.write(record)
        if h.hexdigest() != want:
            part.unlink(); raise RuntimeError(f"{name}: checksum is {h.hexdigest()}, expected {want}")
        part.rename(dest)
        with open(DATA / folder / "provenance.tsv", "a") as log:
            log.write(f"{name}\t{dest.stat().st_size}\t{want} (uncompressed)\t{url} (first {reads} reads)\t{pd.Timestamp.now():%Y-%m-%d}\n")
        print(f"downloaded  {name}  ({dest.stat().st_size/1e6:.1f} MB)")
        return dest
    h = hashlib.sha256()
    with gzip.open(dest, "rb") as fh:
        while block := fh.read(1 << 20): h.update(block)
    if h.hexdigest() != want: raise RuntimeError(f"{dest} is on disk but has another checksum")
    print(f"have        {name}  ({dest.stat().st_size/1e6:.1f} MB)")
    return dest
