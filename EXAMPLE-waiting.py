#!/usr/bin/env python
import wekatui
import curses
#wekatui.disableColor()

class BeepForm(wekatui.ActionForm):
    def create(self, *args, **keywords):
        super(BeepForm, self).create(*args, **keywords)
        #self.keypress_timeout = 10
    
    def while_waiting(self):
        curses.beep()
        
        
class TestApp(wekatui.NPSApp):
    def while_waiting(self):
        curses.beep()
        
    def main(self):
        # These lines create the form and populate it with widgets.
        # A fairly complex screen in only 8 or so lines of code - a line for each control.
        self.keypress_timeout_default = 10
        F = BeepForm(parentApp=self, name = "Welcome to Npyscreen",)
        t = F.add(wekatui.TitleText, name ="Text:", )
        fn = F.add(wekatui.TitleFilename, name ="Filename:")
        dt = F.add(wekatui.TitleDateCombo, name ="Date:")
        s = F.add(wekatui.TitleSlider, out_of=12, name ="Slider", color='DANGER')
        ml= F.add(wekatui.MultiLineEdit,
                  value = """try typing here!\nMutiline text, press ^R to reformat.\n""",
                  max_height=5, rely=9)
        ms= F.add(wekatui.TitleSelectOne, max_height=4, value = [1, ], name="Pick One",
                  values = ["Option1","Option2","Option3"], scroll_exit=True)
        
        # This lets the user play with the Form.
        F.edit()


if __name__ == "__main__":
    App = TestApp()
    App.run()
