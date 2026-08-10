import os
import subprocess
import traceback

def download_video_fast():
    try:
        # 1. Pedir URL
        url = input("Ingrese la URL a descargar: ").strip()
        
        if not url.startswith(("http://", "https://")):
            print("\n[⚠️ Advertencia] La URL no parece válida.")
            
        output_name = input("Ingrese el nombre del archivo de salida (sin extensión): ").strip()
        
        # 2. Selección de modo de descarga
        print("\nSeleccione el método de aceleración:")
        print(" [1] HLS Multihilo NATIVO (--concurrent-fragments 16) [RECOMENDADO / POR DEFECTO]")
        print(" [2] Aria2c External Downloader (-x 16 -s 16)")
        
        opcion = input("\nElija una opción (1 o 2, ENTER para la [1]): ").strip()

        # User-Agent para simular navegador real
        user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        
        # Base del comando
        command = [
            "yt-dlp",
            url,
            "--user-agent", user_agent,
            "-o", f"{output_name}.ts",
            "--no-check-certificates"
        ]

        # Configuración según la opción elegida
        if opcion == "2":
            print("\n[🚀] Configurando descarga acelerada con aria2c...")
            command.extend([
                "--downloader", "aria2c",
                "--external-downloader-args", f'aria2c:-x 16 -s 16 --user-agent="{user_agent}"'
            ])
        else:
            print("\n[⚡] Configurando descarga multihilo nativa (16 fragmentos en paralelo)...")
            command.extend([
                "--concurrent-fragments", "16"
            ])

        # 3. Detección de Mediaset
        es_mediaset = any(dominio in url.lower() for dominio in ["mediaset", "telecinco", "cuatro"])
        
        if es_mediaset:
            print("[ℹ️] Detectado enlace de Mediaset. Aplicando camuflaje específico...")
            command.extend([
                "--add-header", "Origin:https://www.mediaset.es",
                "--add-header", "Referer:https://www.mediaset.es/"
            ])
        
        print("\nIniciando descarga...\n")
        
        # 4. Descarga
        subprocess.run(command, check=True)
        print(f"\n[Éxito] Descarga completada: {output_name}.ts")

    except FileNotFoundError:
        print("\n[❌ Error] No se encontró 'yt-dlp' o el ejecutable seleccionado.")
    except subprocess.CalledProcessError as e:
        print(f"\n[❌ Error de yt-dlp] Código de error: {e.returncode}")
        print("Si el fallo es un 403, comprueba que el token de la URL no haya caducado.")
    except Exception as e:
        print("\n[❌ Error inesperado del Script]")
        traceback.print_exc()

if __name__ == "__main__":
    download_video_fast()
    print("\n" + "="*40)
    input("Presiona INTRO para salir...")