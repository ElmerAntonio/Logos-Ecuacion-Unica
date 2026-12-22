#!/bin/sh
# Descarga los datos grandes de supernovas Pantheon+ (no se guardan en el repositorio por su tamaño: 32 MB).
# Fuente oficial: https://github.com/PantheonPlusSH0ES/DataRelease
set -e
cd "$(dirname "$0")"
tmp=$(mktemp -d)
git clone -q --depth 1 --filter=blob:none --sparse https://github.com/PantheonPlusSH0ES/DataRelease "$tmp/p"
git -C "$tmp/p" sparse-checkout set "Pantheon+_Data/4_DISTANCES_AND_COVAR"
cp "$tmp/p/Pantheon+_Data/4_DISTANCES_AND_COVAR/Pantheon+SH0ES.dat" "$tmp/p/Pantheon+_Data/4_DISTANCES_AND_COVAR/Pantheon+SH0ES_STAT+SYS.cov" datos/
rm -rf "$tmp"
echo "Datos de Pantheon+ listos en teoria/datos/"
