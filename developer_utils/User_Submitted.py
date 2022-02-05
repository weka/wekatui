#!/usr/bin/env python
# encoding: utf-8

import wekatui
import threading
import time
#wekatui.disableColor()
class TestApp(wekatui.NPSApp):
    def main(self):
        def _generateTestData(pager):
            i = 0
            while i <= 6:
                time.sleep(1)
                pager.values.append("Test string!!") 
                pager.update()
                i = i + 1
                if i == 3:
                    wekatui.notify_ok_cancel("procced?")

        # These lines create the form and populate it with widgets.
        # A fairly complex screen in only 8 or so lines of code - a line for each control.
        F = wekatui.FormMultiPageActionWithMenus(name ="Welcome to Npyscreen", )
        t = F.add(wekatui.TitleText, name ="Text:", )
        fn = F.add(wekatui.TitleFilename, name ="Filename:")
        dt = F.add(wekatui.TitleDateCombo, name ="Date:")
        s = F.add(wekatui.TitleSlider, out_of=12, name ="Slider")
        p = F.add(wekatui.Pager, name ="Test DATA")

        mythread = threading.Thread(target=_generateTestData, args=(p,))
        mythread.start()
         
        # The new page is created here.
        new_page = F.add_page()
        
        ml= F.add(wekatui.MultiLineEdit,
                  value = """try typing here!\nMutiline text, press ^R to reformat.\n""",
                  max_height=5, )
        ms= F.add(wekatui.TitleSelectOne, max_height=4, value = [1, ], name="Pick One",
                  values = ["Option1","Option2","Option3"], scroll_exit=True)
        ms2= F.add(wekatui.TitleMultiSelect, max_height =-2, value = [1, ], name="Pick Several",
                   values = ["Option1","Option2","Option3"], scroll_exit=True)
        
        F.switch_page(0)
        
        def on_ok():
            wekatui.notify_confirm("OK Button Pressed!")
        F.on_ok = on_ok
        # This lets the user play with the Form.
        F.edit()
        

if __name__ == "__main__":
    App = TestApp()
    App.run()   
