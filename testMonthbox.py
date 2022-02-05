#!/bin/env python
import wekatui

class MainFm(wekatui.Form):
    def create(self):
        self.mb = self.add(wekatui.MonthBox,
                           use_datetime = True)


class TestApp(wekatui.NPSAppManaged):
    def onStart(self):
        self.addForm("MAIN", MainFm)


if __name__ == "__main__":
    A = TestApp()
    A.run()
