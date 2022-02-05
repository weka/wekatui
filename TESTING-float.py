#!/usr/bin/env python
# encoding: utf-8

import wekatui
#wekatui.disableColor()
class TestApp(wekatui.NPSApp):
    def main(self):
        F  = wekatui.Form(name ="Welcome to Npyscreen", )
        ms = F.add(wekatui.Button, name="Button", max_width=7, rely = -5, relx = -13)
        ml = F.add(wekatui.TitleMultiLine, name="Multiline", relx = -55, rely = 5, max_height=12, values = [1, 2, 3])
        
        F.edit()

if __name__ == "__main__":
    App = TestApp()
    App.run()   
