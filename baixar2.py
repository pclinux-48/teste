import yt_dlp
import os

def download_progress_hook(d):
    """
    Hook de progresso para exibir informa‡äes sobre o download.
    """
    if d['status'] == 'downloading':
        total_bytes_estimate = d.get('total_bytes_estimate')
        downloaded_bytes = d.get('downloaded_bytes')
        speed = d.get('speed')
        eta = d.get('eta')

        if total_bytes_estimate and downloaded_bytes:
            percent_str = f"{downloaded_bytes / total_bytes_estimate * 100:.2f}%"
        else:
            percent_str = "N/A %" # Se o tamanho total nÆo estiver dispon¡vel no in¡cio

        speed_str = f"{speed / 1024 / 1024:.2f} MB/s" if speed else "N/A MB/s"
        eta_str = f"{eta}s" if eta is not None else "N/A s"

        print(f"\rBaixando: {percent_str} de ~{d.get('total_bytes_estimate_str', 'N/A')} a {speed_str}, ETA: {eta_str} - {d.get('filename', 'arquivo')}", end='')

    elif d['status'] == 'finished':
        print(f"\nDownload de '{d.get('filename', 'arquivo')}' conclu¡do com sucesso!")
    elif d['status'] == 'error':
        print(f"\nErro ao baixar '{d.get('filename', 'arquivo')}'.")

def baixar_video_yt_dlp(url, caminho_saida='.', formato='bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'):
    # ... (resto do código da função) ...

    # LINHA ORIGINAL COMENTADA:
    # formato_original = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'

    # TENTE ESTAS ALTERNATIVAS PARA A OPÇÃO 'format' DENTRO DE ydl_opts:
    # Alternativa 1: Um pouco mais flexível com extensões
    formato_alternativo_1 = 'bestvideo+bestaudio/best'
    
    # Alternativa 2: O mais simples, pega o melhor que o yt-dlp conseguir encontrar
    formato_alternativo_2 = 'best'

    ydl_opts = {
        'format': formato_alternativo_1, # << MUDE AQUI para formato_alternativo_1 ou formato_alternativo_2
        'outtmpl': os.path.join(caminho_saida, '%(title)s.%(ext)s'),
        'progress_hooks': [download_progress_hook],
        'nocheckcertificate': True,
        'postprocessors': [{
            'key': 'FFmpegVideoConvertor',
            'preferedformat': 'mp4',
        }],
        'quiet': True,
        'noplaylist': False
    }
    # ... (resto do código da função) ...
    print(f"Iniciando download de: {url}")
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
    except yt_dlp.utils.DownloadError as e:
        print(f"\nOcorreu um erro de download: {e}")
    except Exception as e:
        print(f"\nOcorreu um erro inesperado: {e}")

if __name__ == "__main__":
    video_url = input("Digite a URL do v¡deo do YouTube que vocˆ deseja baixar: ")

    # Pergunta ao usu rio onde salvar o v¡deo
    # output_directory = input("Digite o diret¢rio onde deseja salvar o v¡deo (deixe em branco para salvar aqui): ")
    # if not output_directory:
    #     output_directory = '.' # Diret¢rio atual

    # Para simplificar, vamos salvar no diret¢rio atual ou um subdiret¢rio fixo
    output_directory = "videos_baixados"

    if video_url:
        baixar_video_yt_dlp(video_url, caminho_saida=output_directory)
    else:
        print("Nenhuma URL fornecida.")