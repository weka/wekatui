#!/usr/bin/env python
import wekatui

class TestListClass(wekatui.MultiLine):
	_contained_widgets = wekatui.AnnotateTextboxBase

class TestForm(wekatui.FormMutt):
	MAIN_WIDGET_CLASS = TestListClass

class TestApp(wekatui.NPSApp):
    def main(self):
        F = TestForm()
        F.wStatus1.value = "Status Line "
        F.wStatus2.value = "Second Status Line "
        F.wMain.values   = [str(x) for x in range(500)]
        
        F.edit()


if __name__ == "__main__":
    App = TestApp()
    App.run()
