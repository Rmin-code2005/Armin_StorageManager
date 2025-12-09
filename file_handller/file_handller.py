from threading import Thread
import os
import pandas as pd
import shutil
import matplotlib.pyplot as plt


class FileHandler:
    MEDIA_SCANNING = False
    MUSIC_SCANNING = False

    def __init__(self):
        self.on_status = None  # 🔥 Callback برای پیام‌ها

        self._output_path = None
        self._output_path_music = None
        self._output_path_video = None
        self._output_path_image = None
        self._music_path = None
        self._media_path = None

        self._columns = ['name', 'year_modified', 'size_mb']
        self.video_df = pd.DataFrame(columns=self._columns)
        self.image_df = pd.DataFrame(columns=self._columns)
        self.music_df = pd.DataFrame(columns=self._columns)

    # --------------------------------------------------------------------------------

    def scanner(self, path, file_type):

        if self.on_status:
            self.on_status(f"Scanning {file_type}...")

        if file_type == 'media' and not FileHandler.MEDIA_SCANNING:
            FileHandler.MEDIA_SCANNING = True

            self.video_df = pd.DataFrame(columns=self._columns)
            self.image_df = pd.DataFrame(columns=self._columns)

            image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp', '.tiff', '.tif',
                                '.heic', '.heif', '.svg', '.ico', '.psd'}
            video_extensions = {'.mp4', '.mkv', '.avi', '.mov', '.wmv', '.webm', '.flv', '.m4v'}

            available = image_extensions | video_extensions

            videos = []
            images = []

            for current_dir, _, files in os.walk(path):
                for file in files:
                    ext = os.path.splitext(file)[1].lower()
                    if ext in available:
                        full = os.path.join(current_dir, file)
                        size = round(os.path.getsize(full) / (1024 * 1024), 2)
                        year = pd.to_datetime(os.path.getmtime(full), unit='s').year

                        obj = {'name': full, 'size_mb': size, 'year_modified': year}

                        if ext in video_extensions:
                            videos.append(obj)
                        else:
                            images.append(obj)

            self.video_df = pd.DataFrame(videos)
            self.image_df = pd.DataFrame(images)

            FileHandler.MEDIA_SCANNING = False

        elif file_type == 'music' and not FileHandler.MUSIC_SCANNING:
            FileHandler.MUSIC_SCANNING = True

            self.music_df = pd.DataFrame(columns=self._columns)
            music_ext = {'.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a'}

            musics = []

            for current_dir, _, files in os.walk(path):
                for file in files:
                    ext = os.path.splitext(file)[1].lower()
                    if ext in music_ext:
                        full = os.path.join(current_dir, file)
                        size = round(os.path.getsize(full) / (1024 * 1024), 2)
                        year = pd.to_datetime(os.path.getmtime(full), unit='s').year

                        musics.append({'name': full, 'size_mb': size, 'year_modified': year})

            self.music_df = pd.DataFrame(musics)

            FileHandler.MUSIC_SCANNING = False

        if self.on_status:
            self.on_status("Ready")

    # --------------------------------------------------------------------------------

    def copy_to(self, move_instead=False, progress_callback=None):

        if self.output_path is None:
            raise ValueError("Output path not set")

        action = shutil.move if move_instead else shutil.copy2

        total = len(self.music_df) + len(self.video_df) + len(self.image_df)
        done = 0
        errors = 0

        def transfer(df, base):
            nonlocal done, errors

            for _, row in df.iterrows():
                src = row['name']
                year = str(row['year_modified'])

                dest_folder = os.path.join(base, year)
                os.makedirs(dest_folder, exist_ok=True)

                dest = os.path.join(dest_folder, os.path.basename(src))

                name, ext = os.path.splitext(dest)
                counter = 1
                while os.path.exists(dest):
                    dest = f"{name}_{counter}{ext}"
                    counter += 1

                try:
                    action(src, dest)
                except:
                    errors += 1

                done += 1
                if total > 0 and progress_callback:
                    progress_callback((done / total) * 100, f"{done}/{total} فایل")

        transfer(self.music_df, self._output_path_music)
        transfer(self.video_df, self._output_path_video)
        transfer(self.image_df, self._output_path_image)

        self.music_df = pd.DataFrame(columns=self._columns)
        self.video_df = pd.DataFrame(columns=self._columns)
        self.image_df = pd.DataFrame(columns=self._columns)

        return done, errors

    # --------------------------------------------------------------------------------
    # PATH SETTERS

    @property
    def output_path(self):
        return self._output_path

    @output_path.setter
    def output_path(self, p):
        if p is None:
            raise ValueError("output_path cannot be None")

        self._output_path = p
        self._output_path_music = os.path.join(p, "music")
        self._output_path_video = os.path.join(p, "videos")
        self._output_path_image = os.path.join(p, "images")

        os.makedirs(self._output_path, exist_ok=True)
        os.makedirs(self._output_path_music, exist_ok=True)
        os.makedirs(self._output_path_video, exist_ok=True)
        os.makedirs(self._output_path_image, exist_ok=True)

    # ---------------------------------------------

    @property
    def media_path(self):
        return self._media_path

    @media_path.setter
    def media_path(self, p):
        if p is None or not os.path.isdir(p):
            raise ValueError("Invalid media path")

        self._media_path = p

        if self.on_status:
            self.on_status("Scanning media...")

        Thread(target=lambda: self.scanner(p, "media"), daemon=True).start()

    # ---------------------------------------------

    @property
    def musics_path(self):
        return self._music_path

    @musics_path.setter
    def musics_path(self, p):
        if p is None or not os.path.isdir(p):
            raise ValueError("Invalid music path")

        self._music_path = p

        if self.on_status:
            self.on_status("Scanning music...")

        Thread(target=lambda: self.scanner(p, "music"), daemon=True).start()


# --------------------------------------------------------------------------------
class Ploter:
    def __init__(self, handler):
        self.handler = handler

    def _format_bytes(self, mb):
        if mb < 1024:
            return f"{mb:.1f} MB"
        elif mb < 1024 * 1024:
            return f"{mb / 1024:.1f} GB"
        else:
            return f"{mb / (1024 * 1024):.1f} TB"

    def circle_plot(self):
        try:
            sizes = {}

            if not self.handler.music_df.empty:
                sizes["Music"] = self.handler.music_df["size_mb"].sum()
            if not self.handler.video_df.empty:
                sizes["Videos"] = self.handler.video_df["size_mb"].sum()
            if not self.handler.image_df.empty:
                sizes["Images"] = self.handler.image_df["size_mb"].sum()

            if not sizes:
                fig, ax = plt.subplots(figsize=(6, 6))
                ax.text(0.5, 0.5, "No files found", ha="center", va="center")
                ax.axis("off")
                return fig

            total = sum(sizes.values())

            fig, ax = plt.subplots(figsize=(7, 6))

            ax.pie(
                sizes.values(),
                labels=sizes.keys(),
                autopct=lambda p: f"{p:.1f}%\n{self._format_bytes(p / 100 * total)}",
                startangle=90,
                textprops={"fontsize": 12}
            )

            ax.axis("equal")
            ax.set_title("Storage Distribution")

            return fig

        except Exception as e:
            fig, ax = plt.subplots()
            ax.text(0.5, 0.5, f"Error: {e}", ha="center", va="center")
            return fig
