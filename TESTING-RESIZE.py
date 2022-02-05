#!/usr/bin/env python
import wekatui
class TestApp(wekatui.NPSApp):
    def main(self):
        # These lines create the form and populate it with widgets.
        # A fairly complex screen in only 8 or so lines of code - a line for each control.
        wekatui.setTheme(wekatui.Themes.ColorfulTheme)
        F = wekatui.SplitForm(name ="Welcome to Npyscreen", )
        t = F.add(wekatui.Textfield, name ="Text:", )
        t1 = F.add(wekatui.TitleText, name ="Text:", )
        t2 = F.add(wekatui.TitleMultiSelect, name="Testing", values=range(200))
        # This lets the user play with the Form.
        F.edit()


if __name__ == "__main__":
    App = TestApp()
    App.run()
