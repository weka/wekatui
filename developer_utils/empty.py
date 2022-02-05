import wekatui

class MyTestApp(wekatui.NPSAppManaged):
    def onStart(self):
        self.registerForm("MAIN", MainForm())

class MainForm(wekatui.Form):
    def create(self):
        self.add(wekatui.Textfield, color='CRITICAL', value='Testing Testing')
        self.color = "CRITICAL"
        pass

def main():
    TA = MyTestApp()
    TA.run()


if __name__ == '__main__':
    main()
