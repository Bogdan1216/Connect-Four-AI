from src.tests.tests import TestBoard
from src.ui.ui import UI

tests = TestBoard()
tests.testAll()

ui = UI()

ui.run()
