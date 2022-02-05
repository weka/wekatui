import wekatui

class myEmployeeForm(wekatui.Form):
    def afterEditing(self):
        self.parentApp.NEXT_ACTIVE_FORM = None

    def create(self):
       self.myName        = self.add(wekatui.TitleText, name='Name')
       self.myDepartment = self.add(wekatui.TitleSelectOne, scroll_exit=True, max_height=3, name='Department', values = ['Department 1', 'Department 2', 'Department 3'])
       self.myDate        = self.add(wekatui.TitleDateCombo, name='Date Employed')

class MyApplication(wekatui.NPSAppManaged):
   def onStart(self):
       self.addForm('MAIN', myEmployeeForm, name='New Employee')
       # A real application might define more forms here.......
       
if __name__ == '__main__':
   TestApp = MyApplication().run()
   print "All objects, baby."

