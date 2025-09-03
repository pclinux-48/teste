import yt_dlp
import os

def baixar_video():
    # Criar pasta para downloads se não existir
    pasta_downloads = os.path.join(os.getcwd(), "YouTube")
    #pasta_downloads = os.path.join(os.path.expanduser("~"), "Downloads", "YouTube")
    if not os.path.exists(pasta_downloads):
        os.makedirs(pasta_downloads)

    # Solicitar URL do vídeo
    url = input("Digite a URL do vídeo do YouTube: ")

    # Configurações do yt-dlp
    opcoes = {
        'format': 'best',  # Melhor qualidade disponível
        'outtmpl': os.path.join(pasta_downloads, '%(title)s.%(ext)s'),  # Formato do nome do arquivo
        'progress_hooks': [mostrar_progresso],  # Função para mostrar progresso
    }

    # Iniciar download
    try:
        with yt_dlp.YoutubeDL(opcoes) as ydl:
            print("\nIniciando download...")
            ydl.download([url])
            print("\nDownload concluído com sucesso!")
            print(f"O vídeo foi salvo em: {pasta_downloads}")
    except Exception as e:
        print(f"\nErro ao baixar o vídeo: {str(e)}")

def mostrar_progresso(d):
    if d['status'] == 'downloading':
        # Mostrar progresso do download
        porcentagem = d.get('_percent_str', '0%')
        velocidade = d.get('_speed_str', 'N/A')
        tamanho = d.get('_total_bytes_str', 'N/A')
        print(f'\rBaixando: {porcentagem} de {tamanho} ({velocidade})', end='')

if __name__ == "__main__":
    print("=== Download de Vídeos do YouTube ===")
    while True:
        baixar_video()
        continuar = input("\nDeseja baixar outro vídeo? (s/n): ").lower()
        if continuar != 's':
            break
    print("\nPrograma finalizado!")