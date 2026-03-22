from pathlib import Path
import yt_dlp
from tqdm import tqdm

DEFAULT_OUTPUT_DIR = Path("downloads")

class ProgressHook:
    def __init__(self): self.pbar = None
    def __call__(self, d):
        if d['status'] == 'downloading':
            if not self.pbar:
                total = d.get('total_bytes') or d.get('total_bytes_estimate')
                self.pbar = tqdm(total=total, unit='B', unit_scale=True, desc="Скачиваю", leave=True)
            self.pbar.update(d.get('downloaded_bytes', 0) - self.pbar.n)
        elif d['status'] == 'finished' and self.pbar:
            self.pbar.close()
            self.pbar = None
            print("Готово!")

def download(urls, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)

    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': str(out_dir / '%(title)s.%(ext)s'),
        'noplaylist': True,
        'ignoreerrors': True,
        'continuedl': True,
        'merge_output_format': 'mp4',
        'progress_hooks': [ProgressHook()],
        'quiet': False,
    }

    print(f"\nСкачивание видео TikTok...\nПапка: {out_dir.resolve()}\n")

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download(urls)
        print("\nВсе видео скачаны!")
    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    print("Вставьте ссылки на видео TikTok (одну или несколько через пробел или Enter по одной)")
    print("Пример: https://www.tiktok.com/@user/video/1234567890123456789")
    print("Для выхода введите пустую строку\n")

    urls = []
    while True:
        url = input("Ссылка на видео (Enter = запустить скачивание): ").strip()
        if not url:
            break
        if 'tiktok.com' in url:
            urls.append(url)
        else:
            print("Это не похоже на ссылку TikTok. Пропущено.")

    if not urls:
        print("Нет ссылок. Выход.")
        sys.exit(1)

    download(urls, DEFAULT_OUTPUT_DIR)
