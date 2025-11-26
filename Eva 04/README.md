# Mi Algoritmo SHA-256

Este proyecto implementa un CLI para calcular el hash SHA-256 de un archivo y está preparado para empaquetado en Windows.

## Estructura
- `src/main.py` - Código fuente.
- `installer/mi-algoritmo.wxs` - Plantilla WiX para generar MSI.
- `installer/build_installer.ps1` - Script PowerShell para construir MSI (requiere WiX + PyInstaller).
- `tests/test_hash.py` - Prueba automatizada con pytest.
- `.github/workflows/build.yml` - Pipeline de ejemplo (GitHub Actions).
- `CHECKSUMS.txt` - Checksum de artefactos.
- `firma.asc` - Firma GPG (ejemplo).
- `ADR.md` - Registro de decisiones técnicas.

## Instalación local (test)
1. Instalar Python 3.11.
2. `pip install pyinstaller`
3. `pyinstaller --onefile src/main.py --name sha256`
4. Ejecutable en `dist/sha256.exe` (Windows) o `dist/sha256` (Linux/Mac).

## Uso
```
sha256 archivo.txt
```

## Desinstalación
Si instalas el MSI, utiliza el panel de control -> Programas para desinstalar.

## Integridad
Se incluyen archivos `CHECKSUMS.txt` y `firma.asc` (ejemplos) para mostrar el proceso.
