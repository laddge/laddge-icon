from PIL import Image

SIZE = (32,  32)
PALETTE_N = 8


def main():
    img = Image.open("laddge.png").convert("P").resize(SIZE)
    img.putpalette(img.getpalette()[:3*PALETTE_N])
    img.save("laddge.min.webp")


if __name__ == "__main__":
    main()
