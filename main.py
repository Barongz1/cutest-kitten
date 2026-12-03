import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "kitten.jpg")
    # Fail loudly instead of submitting an entry the gate would refuse:
    # the gate wants a whole PNG or JPEG of at most 1 MiB and 1024x1024.
    if not os.path.isfile(src):
        sys.exit("kitten.jpg is missing from the entry")
    size = os.path.getsize(src)
    if size == 0:
        sys.exit("kitten.jpg is empty")
    if size > 1048576:
        sys.exit("kitten.jpg is %d bytes, over the 1 MiB limit" % size)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != size:
        sys.exit("entry.png was not written completely")


if __name__ == "__main__":
    main()
