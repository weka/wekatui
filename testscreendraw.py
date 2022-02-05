#!/usr/bin/env python

import wekatui
class A(wekatui.NPSApp):
    def main(self):
        scr = F()
        scr.edit()

class F(wekatui.TitleFooterForm):
    def create(self):
        b = []
        for n in range(self.widget_useable_space(rely=self.nextrely)[0]):
            b.append(self.add(wekatui.Button, name="%s %s %s" % (n, self.BLANK_LINES_BASE, self.widget_useable_space()[0])))

if __name__ == '__main__':
    a = A()
    a.run()