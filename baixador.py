import yt_dlp
import os

def baixar_video(url, caminho_salvar='./'):
    try:
        # Configurações do yt-dlp
        ydl_opts = {
            'outtmpl': os.path.join(caminho_salvar, '%(title)s.%(ext)s'),
            'quiet': False,  # Mostra logs no console
            'no_warnings': False,
            'extract_flat': False,
            'force_ipv4': True,
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        }

        print("⏳ Iniciando download...")

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            titulo = info.get('title', 'vídeo')
            print(f"✅ Download concluído: '{titulo}'")

    except Exception as e:
        print(f"❌ Erro: {str(e)}")

if __name__ == "__main__":
    print("=== Downloader de Vídeos (yt-dlp) ===")
    url = input("Cole a URL do YouTube: ").strip()
    caminho = input("Pasta para salvar (Enter=pasta atual): ").strip()

    # Verifica se o caminho existe
    if caminho and not os.path.exists(caminho):
        os.makedirs(caminho)

    baixar_video(url, caminho if caminho else './')