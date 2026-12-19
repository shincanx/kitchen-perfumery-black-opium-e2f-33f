import os

TEXT = "Black Opium-inspired EDP, 30.0g, about 35ml (not the original). Weigh in 0.1g steps: perfumer's alcohol 24.6g. Top: pear accord 0.4g, pink pepper oil 0.2g. Heart: coffee absolute 1.2g, jasmine absolute 0.6g, orange blossom absolute 0.5g. Base: vanilla absolute 1.6g, patchouli oil 0.5g, cedarwood oil 0.4g. Fragrance 5.4g = 18%, sums to 30.0g. Put alcohol in a clean glass bottle; add base, then heart, then top; swirl 1 minute, cap tight. Rest cool and dark 3 weeks, swirling daily in week 1; cure 1 more week untouched. If cloudy, chill 2 hours and coffee-filter once into a spray bottle. Patch-test 1 spray on inner elbow, wait 48 hours; stop if red or itchy. Flammable: no heat or flame; keep from eyes and children."


def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
