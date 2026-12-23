import os

from kivy.lang import Builder
from kivy.uix.video import Video
from kivymd.app import MDApp
from kivymd.uix.filemanager import MDFileManager

try:
    import ffpyplayer  # nécessaire pour lire la vidéo
    LECTURE_POSSIBLE = True
except ImportError:
    LECTURE_POSSIBLE = False

KV = """
MDScreen:
    MDCard:
        orientation: "vertical"
        padding: "16dp"
        spacing: "12dp"
        size_hint: .9, .8
        pos_hint: {"center_x": .5, "center_y": .5}
        radius: [20]
        elevation: 4

        BoxLayout:
            id: zone_video

        MDLabel:
            id: nom
            text: "Aucune vidéo choisie"
            halign: "center"
            adaptive_height: True

        MDRectangleFlatIconButton:
            icon: "folder"
            text: "Choisir une vidéo"
            pos_hint: {"center_x": .5}
            on_release: app.ouvrir()
"""

EXTENSIONS = [".mp4", ".mkv", ".avi", ".mov", ".3gp", ".webm"]


class VideoApp(MDApp):
    video = None

    def build(self):
        self.gestionnaire = MDFileManager(
            exit_manager=self.fermer,
            select_path=self.choisir,
            selector="file",
            ext=EXTENSIONS + [e.upper() for e in EXTENSIONS],
        )
        return Builder.load_string(KV)

    def on_start(self):
        try:  # uniquement dans un APK Android
            from android.permissions import request_permissions
            request_permissions([
                "android.permission.READ_EXTERNAL_STORAGE",
                "android.permission.READ_MEDIA_VIDEO",
            ])
        except ImportError:
            pass

    def ouvrir(self):
        dossier = "/storage/emulated/0"
        if not os.path.isdir(dossier):
            dossier = os.path.expanduser("~")
        self.gestionnaire.show(dossier)

    def choisir(self, chemin):
        if not os.path.isfile(chemin):
            return
        self.fermer()
        self.root.ids.nom.text = os.path.basename(chemin)

        zone = self.root.ids.zone_video
        if self.video:
            self.video.state = "stop"
        zone.clear_widgets()

        if LECTURE_POSSIBLE:
            self.video = Video(source=chemin, state="play")
            zone.add_widget(self.video)
        else:
            self.root.ids.nom.text += "\n(lecture impossible sans ffpyplayer)"

    def fermer(self, *args):
        self.gestionnaire.close()


VideoApp().run()
