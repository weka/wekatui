#!/usr/bin/env python
import wekatui

class EditorFormExample(wekatui.FormMutt):
    MAIN_WIDGET_CLASS = wekatui.MultiLineEdit

class TestApp(wekatui.NPSApp):
    def main(self):
        F = EditorFormExample()
        F.wStatus1.value = "Status Line "
        F.wStatus2.value = "Second Status Line "
        
        F.edit()


if __name__ == "__main__":
    App = TestApp()
    App.run()
