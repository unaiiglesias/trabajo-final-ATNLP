"""Extract the QA files and the Wikipedia evidence from triviaqa-rc.tar.gz.

We do not use `tar -x` because some evidence file names contain characters
that are not valid on Windows (e.g. '?' or ':'). Here every evidence file is
saved with src.data.safe_filename(), and src.data.read_evidence() applies the
same mapping when reading, so the code works the same on Windows and Linux.
The web evidence is skipped because we only use the Wikipedia domain.

Usage:
    python scripts/extract_evidence.py --archive data/raw/triviaqa-rc.tar.gz --out-dir data/raw/triviaqa-rc
"""

import argparse
import os
import sys
import tarfile

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.data import safe_filename

WIKI_PREFIX = "evidence/wikipedia/"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", default="data/raw/triviaqa-rc.tar.gz")
    parser.add_argument("--out-dir", default="data/raw/triviaqa-rc")
    args = parser.parse_args()

    qa_dir = os.path.join(args.out_dir, "qa")
    wiki_dir = os.path.join(args.out_dir, "evidence", "wikipedia")
    os.makedirs(qa_dir, exist_ok=True)
    os.makedirs(wiki_dir, exist_ok=True)

    n_wiki = 0
    n_renamed = 0
    # "r|gz" reads the archive as a stream, which is much faster for a big .tar.gz
    with tarfile.open(args.archive, "r|gz") as tar:
        for member in tar:
            if not member.isfile():
                continue
            name = member.name
            if name.startswith("qa/"):
                out_path = os.path.join(qa_dir, os.path.basename(name))
            elif name.startswith(WIKI_PREFIX):
                original = name[len(WIKI_PREFIX):]
                safe = safe_filename(original)
                if safe != original:
                    n_renamed += 1
                out_path = os.path.join(wiki_dir, safe)
                n_wiki += 1
            else:
                continue  # web evidence and other files are not needed

            data = tar.extractfile(member).read()
            with open(out_path, "wb") as f:
                f.write(data)

    print(f"Extracted {n_wiki} wikipedia documents ({n_renamed} with renamed file names)")


if __name__ == "__main__":
    main()
