# make.fun bounty u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221:
# one funny Wi-Fi router excuse line (<= 160 chars) written to /output/entry.txt.

import os

LINE = "Your call used 2.4 GHz. My microwave is heating soup and I took its side."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
