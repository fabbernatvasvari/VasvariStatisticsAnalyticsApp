from notCategorizedYet.Student import Student
from notCategorizedYet.Window import Window

DUMMY_DATABASE = "data.txt"
LABELS_SOURCE_FILE = "labelsSourceFile.txt"

class questionnaire:
    pass


def runWindow():
    window: Window = Window()
    window.open()
    window.putBaseForm(LABELS_SOURCE_FILE)
    window.display(questionnaire)