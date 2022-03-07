import wekatui
#from .fmDataInputForm import DataInputForm

class TestForm(wekatui.DataInputForm):
    def __init__(self, parentApp=None, help='', left_button_text="Cancel", right_button_text="OK"):
        print("something")
        super().__init__(help, left_button_text, right_button_text)

    def create(self):

        self.field1 = self.add(wekatui.FixedText,
                           value="Host Configuration Reference",
                           color='NO_EDIT',
                           editable=False)

class TestApp(wekatui.NPSAppManaged):
    STARTING_FORM = "TestForm1"  # the first form to display

    def __init__(self):
        print("something else")
        super().__init__()

    def onStart(self):
        firstform = TestForm(parentApp=self, help="help message")
        self.registerForm("TestForm1", firstform)
        #self.addForm("TestForm1", TestForm, "Testing WekaTUI Data Input Form")

    # on exit of application - when next form is None
    def onCleanExit(self):
        pass  # We might want to do something here; perhaps move the output task here?

if __name__ == '__main__':
    myApp = TestApp()
    myApp.run()