#!/usr/bin/env bash
# Regenera el ASCII art del README a partir de assets/avatar-blog.png
# Usa https://github.com/TheZoraiz/ascii-image-converter
set -euo pipefail
cd "$(dirname "$0")/.."
ascii-image-converter assets/avatar-blog.png --braille --width 60 --threshold 110
