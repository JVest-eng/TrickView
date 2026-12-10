import sys

from PySide6.QtWidgets import QApplication, QMainWindow, QLabel


def Main():
    mApp = QApplication(sys.argv)
    mWindow = QMainWindow()
    mWindow.setWindowTitle("TrickViewer")
    mWindow.resize(1280, 720) #magic numbers are bad, but this is a simple example
    mLabel = QLabel("TrickViewer is running!")
    mWindow.setCentralWidget(mLabel)
    mWindow.show()
    return mApp.exec()
pass

if __name__ == "__main__":
    sys.exit(Main())