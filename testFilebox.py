import wekatui

class MyTestApp(wekatui.NPSAppManaged):
    def onStart(self):
        self.addFormClass("MAIN", MainForm)

class MainForm(wekatui.FileSelector):
    pass

def main():
    TA = MyTestApp()
    TA.run()

def test_function(scr):
    t = wekatui.selectFile('~/', )
    wekatui.notify_confirm(title='Selected File', message=t)
if __name__ == '__main__':
    #main()
    print(wekatui.wrapper(test_function))
