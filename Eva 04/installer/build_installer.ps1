# Requiere: WiX Toolset (candle.exe, light.exe) y PyInstaller en PATH
pyinstaller --onefile ../src/main.py --name sha256

# Mover el ejecutable generado a dist/
Move-Item -Path "dist\sha256.exe" -Destination "dist\sha256.exe" -Force

# Generar MSI con WiX
candle mi-algoritmo.wxs
light mi-algoritmo.wixobj -o mi-algoritmo.msi

Write-Output "MSI generado: mi-algoritmo.msi (en el directorio actual)"
