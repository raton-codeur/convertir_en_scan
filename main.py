from pathlib import Path
import argparse
import cv2

VALID_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"}

def scan_document(input_path: Path):
    img = cv2.imread(str(input_path))
    if img is None:
        raise FileNotFoundError(f"Impossible de lire : {input_path}")

    # Niveaux de gris
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Correction des variations d'éclairage
    background = cv2.GaussianBlur(gray, (0, 0), 35)
    normalized = cv2.divide(gray, background, scale=255)

    # Amélioration locale du contraste
    clahe = cv2.createCLAHE(
        clipLimit=2.5,
        tileGridSize=(8, 8)
    )
    result = clahe.apply(normalized)

    # Léger débruitage
    result = cv2.fastNlMeansDenoising(result, None, h=5)

    output_path = input_path.with_name(f"{input_path.stem}_scan.jpg")

    if not cv2.imwrite(
        str(output_path),
        result,
        [cv2.IMWRITE_JPEG_QUALITY, 95]
    ):
        raise RuntimeError(f"Impossible d'écrire {output_path}")

    print(f"Image enregistrée : {output_path}")

def main():
    parser = argparse.ArgumentParser(
        description="Transforme une image en rendu type scanner."
    )
    parser.add_argument(
        "images",
        nargs="+",
        help="Images à traiter"
    )
    args = parser.parse_args()
    for image in args.images:
        path = Path(image)

        if path.suffix.lower() not in VALID_EXTENSIONS:
            print(f"Ignoré : {path.name} (extension non valide)")
            continue

        try:
            scan_document(path)
        except Exception as e:
            print(f"Erreur avec {path.name} : {e}")

if __name__ == "__main__":
    main()
