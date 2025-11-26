# ADR 001 – Elección del algoritmo SHA256

Se eligió un algoritmo de hashing debido a:

- Entrada/salida simple
- Compatible con CLI
- Fácil de probar
- Reproducible en CI/CD

# ADR 002 – Uso de Python + PyInstaller

Motivos:

- Simplicidad
- Cross-platform
- Genera ejecutable nativo para Windows

# ADR 003 – Instalador MSI con WiX

Razones:

- Estándar de Windows
- Soporta desinstalador
- Fácil de automatizar en CI
