from pathlib import Path
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import label


def remove_outer_black_background(image_path, tolerance=15):
  image_path = Path(image_path)
  # Fichier de sortie dans le même dossier avec le suffixe _propre
  output_path = image_path.with_name(f"{image_path.stem}_propre.png")

  # Charger l'image en RGBA
  img = Image.open(image_path).convert("RGBA")
  arr = np.array(img, dtype=float)

  r, g, b, a = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2], arr[:, :, 3]

  # Isoler les pixels sombres
  is_black = (r <= tolerance) & (g <= tolerance) & (b <= tolerance)

  # Composantes connexes
  labeled_array, _ = label(is_black)

  # Identifier le fond extérieur qui touche les bords
  edge_labels = set()
  edge_labels.update(labeled_array[0, :].flatten())
  edge_labels.update(labeled_array[-1, :].flatten())
  edge_labels.update(labeled_array[:, 0].flatten())
  edge_labels.update(labeled_array[:, -1].flatten())
  edge_labels.discard(0)

  outer_background_mask = np.isin(labeled_array, list(edge_labels))

  # Appliquer la transparence uniquement sur le fond extérieur
  arr[:, :, 3] = np.where(outer_background_mask, 0, 255)

  # Sauvegarder
  result_img = Image.fromarray(np.uint8(arr), "RGBA")
  result_img.save(output_path, "PNG")
  print(f"[OK] Fait : {output_path.name}")


if __name__ == "__main__":
  if len(sys.argv) > 1:
    remove_outer_black_background(sys.argv[1])
  else:
    print("Glisse et dépose une image sur le fichier .bat !")