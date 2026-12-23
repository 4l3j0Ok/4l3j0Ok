#!/usr/bin/env bash
# Regenera el ASCII art del README a partir de assets/avatar-blog.png
# Usa https://github.com/TheZoraiz/ascii-image-converter
set -euo pipefail
cd "$(dirname "$0")/.."
# nota: assets/avatar-blog.png ya viene recortado al bounding box del
# canal alfa (se le sacó el margen transparente) para no desperdiciar
# resolución del ascii art en espacio vacío.
ascii-image-converter assets/avatar-blog.png --braille --width 40 --threshold 110
