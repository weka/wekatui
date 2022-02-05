#!/usr/bin/env python
# encoding: utf-8

import wekatui
#wekatui.disableColor()
class TestApp(wekatui.NPSApp):
	def main(self):
		# These lines create the form and populate it with widgets.
		# A fairly complex screen in only 8 or so lines of code - a line for each control.
		F = wekatui.ActionForm(name ="Welcome to Npyscreen", )
		t = F.add(wekatui.TitleText, name ="Text:", value="This is unicode: éé ≈∂ƒ© and it works on unicode terminals")
		fn = F.add(wekatui.TitleFilename, name ="Filename:")
		dt = F.add(wekatui.TitleDateCombo, name ="Date:")
		s = F.add(wekatui.TitleSlider, out_of=12, name ="Slider")
		ml= F.add(wekatui.MultiLineEdit,
                  value = """try typing here!\nMutiline text, press ^R to reformat.\n""",
                  max_height=5, rely=9)
		cb = F.add(wekatui.Checkbox, name ="A Checkbox é")
		bn = F.add(wekatui.MiniButton, name ="Button Testing Testing éß", )

		ms= F.add(wekatui.TitleSelectOne, max_height=2, value = [1, ], name="Pick One",
                  values = ["Option1","Option2","Option3"], scroll_exit=True)
		
		
		ms2= F.add(wekatui.TitleMultiSelect, max_height=2, value = [1, ], name="Pick Several",
                   values = ["Option1","Option2","Option3"], scroll_exit=True)
        
		# This lets the user play with the Form.
		F.edit()


if __name__ == "__main__":
	App = TestApp()
	App.run()
	App = TestApp()
	App.run()
	
