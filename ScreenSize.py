#!/usr/bin/env python
import wekatui
import curses

class TestApp(wekatui.NPSApp):
	def main(self):
		self.F = wekatui.Form(name ="Welcome to Npyscreen")
		self.t = self.F.add(wekatui.TitleText, name ="Text:")
		while 1:
			self.update_values()
			curses.flash()
			curses.napms(100)
	
	def update_values(self):
		self.t.value = "y: %s x: %s" % (self.F._max_physical())
		self.F.display()



if __name__ == '__main__':
	A = TestApp()
	A.run()
