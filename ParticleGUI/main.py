#!/usr/bin/env -S uv run --script

import sys
import traceback

from ncca.ngl import Vec3
from ncca.ngl.widgets import Vec3Widget
from PySide6.QtCore import QFile
from PySide6.QtGui import QSurfaceFormat
from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget

from PyNGLScene import PyNGLScene


class Loader(QUiLoader):
    def createWidget(self, class_name, parent=None, name=""):
        if class_name == "Vec3Widget":
            return Vec3Widget(parent)
        return super().createWidget(class_name, parent, name)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.load_ui("MainWidget.ui")
        self.resize(1024, 720)
        self.scene = PyNGLScene()
        self.centralWidget().layout().addWidget(self.scene, 0, 0, 2, 2)
        self._set_custom_widget()
        self._connect_signals_and_slots()

    def _set_custom_widget(self):
        self.emitter_pos.set_name("Emitter Pos")
        self.emitter_pos.set_range(-20, 20)
        self.emitter_pos.set_single_step(1.0)

    def _connect_signals_and_slots(self):
        self.max_alive.valueChanged.connect(self.scene.update_max_alive)
        self.num_per_frame.valueChanged.connect(self.scene.update_num_per_frame)
        self.num_life_time.valueChanged.connect(self.scene.update_num_life_time)
        self.emitter_pos.valueChanged.connect(self.scene.update_emitter_pos)

    def load_ui(self, ui_file_name: str) -> None:
        """
        Load ui from file
        """

        try:
            loader = Loader()
            ui_file = QFile(ui_file_name)
            ui_file.open(QFile.ReadOnly)
            loaded_ui = loader.load(ui_file, self)
            self.setCentralWidget(loaded_ui)
            # add all children with object names as attributes of this class
            for child in loaded_ui.findChildren(QWidget):
                name = child.objectName()
                if name:
                    setattr(self, name, child)
            ui_file.close()
        except Exception:
            print(f"Error loading ui file {ui_file_name}")
            raise


def main():
    app = QApplication(sys.argv)
    format = QSurfaceFormat()
    format.setMajorVersion(4)
    format.setMinorVersion(6)
    format.setProfile(QSurfaceFormat.CoreProfile)
    QSurfaceFormat.setDefaultFormat(format)
    print(f"{format.profile()} OpenGL {format.majorVersion()} {format.minorVersion()}")

    try:
        window = MainWindow()
        window.show()
        sys.exit(app.exec())
    except Exception as e:
        print(f"Application error {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
