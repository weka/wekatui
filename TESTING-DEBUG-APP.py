#!/usr/bin/python
import curses
import wekatui
import unittest

wekatui.add_test_input_from_iterable('This is a test')
wekatui.TEST_SETTINGS['TEST_INPUT'].append(curses.KEY_DOWN)
wekatui.TEST_SETTINGS['TEST_INPUT'].append("^X")
wekatui.TEST_SETTINGS['CONTINUE_AFTER_TEST_INPUT'] = True

class TestForm(wekatui.FormWithMenus):
    def create(self):
        self.myTitleText = self.add(wekatui.TitleText, name="Events (Form Controlled):", editable=True)

class TestApp(wekatui.StandardApp):
    def onStart(self):
        self.addForm("MAIN", TestForm)

class Tests(unittest.TestCase):
    def setUp(self):
        self.testApp = TestApp()
        
    def test_text_entry(self):
        wekatui.TEST_SETTINGS['TEST_INPUT'] = [ch for ch in 'This is a test']
        wekatui.TEST_SETTINGS['TEST_INPUT'].append(curses.KEY_DOWN)
        
        
        

if __name__ == '__main__':
    #TestMemory()
    A = TestApp()
    A.run()