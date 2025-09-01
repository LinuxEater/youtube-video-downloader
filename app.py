from pytubefix import YouTube
from pytubefix.cli import on_progress


link = 'https://www.youtube.com/watch?v=puymQ31SgG0'

#pasta destino
destiny_folder = 'folder'

yt = YouTube(link, on_progress_callback=on_progress)

print(yt.title)

ys = yt.streams.get_highest_resolution()
ys.download(output_path=destiny_folder)