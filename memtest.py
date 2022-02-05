#!/usr/bin/env python
import wekatui
import EXAMPLE

#def Mainloop(scr):
#	while 1:
#		sampleform()
#
#def sampleform():
#	F = wekatui.Form(name = "Welcome to Npyscreen")
#	t = F.add(wekatui.TitleText, name = "Text:")
#	p = F.add(wekatui.TitlePassword, name = "Password:")
#	fn = F.add(wekatui.TitleFilename, name = "Filename:")
#	s = F.add(wekatui.TitleSlider, out_of=12, name = "Slider")
#	ml= F.add(wekatui.MultiLineEdit, value = "try typing here! Mutiline text, press ^R to reformat.", max_height=4)
#	ms= F.add(wekatui.MultiSelect, max_height=4, value = [1,], values = ["Option1","Option2","Option3"], scroll_exit=True)

class TestMem(wekatui.NPSApp):
	def main(self):
		F = wekatui.Form(name ="Welcome to Npyscreen")
		t = F.add(wekatui.TitleText, name ="Text:")
		p = F.add(wekatui.TitlePassword, name ="Password:")
		fn = F.add(wekatui.TitleFilename, name ="Filename:")
		s = F.add(wekatui.TitleSlider, out_of=12, name ="Slider")
		ml= F.add(wekatui.MultiLineEdit, value ="try typing here! Mutiline text, press ^R to reformat.", max_height=3, rely=7)
		ms= F.add(wekatui.MultiSelect, max_height=4, value = [1, ], values = ["Option1", "Option2", "Option3"], scroll_exit=True)
		
		F.display()
		
if __name__ == "__main__":
	Test = TestMem()
	Test.run()
	while 1:
		Test = TestMem()
		Test.main()
	
