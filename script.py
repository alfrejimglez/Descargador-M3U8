import os
import subprocess
from datetime import datetime

def main():
    # Pedir URL al usuario
    url = input("Introduce la URL del .m3u8: ").strip()

    if not url:
        print("❌ No se proporcionó ninguna URL.")
        return

    # Nombre de salida con fecha y hora
    nombre_salida = datetime.now().strftime("video_%Y%m%d_%H%M%S.mp4")

    # Ruta absoluta en la misma carpeta del script
    ruta_salida = os.path.join(os.path.dirname(os.path.abspath(__file__)), nombre_salida)

    # Comando FFmpeg
    comando = [
        "ffmpeg",
        "-i", url,          # entrada
        "-c", "copy",       # no recodificar, solo copiar
        "-bsf:a", "aac_adtstoasc",  # necesario para HLS con AAC
        ruta_salida
    ]

    print(f"\n⏬ Descargando con ffmpeg...\nArchivo destino: {ruta_salida}\n")

    try:
        subprocess.run(comando, check=True)
        print(f"✅ Descarga completada: {ruta_salida}")
    except subprocess.CalledProcessError:
        print("❌ Ocurrió un error durante la descarga.")

if __name__ == "__main__":
    main()
