from pathlib import Path


LINE = "The cactus gets watered out of pity. The fern gets misted out of love. I get a lecture on resilience. I am pressing charges."


def main():
    assert 1 <= len(LINE) <= 140
    assert len(LINE.splitlines()) == 1 and "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip()
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes((LINE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
