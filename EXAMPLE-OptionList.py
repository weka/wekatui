#!/usr/bin/env python
# encoding: utf-8


# The system here is an experimental one. See documentation for details.




import wekatui
class TestApp(wekatui.NPSApp):
    def main(self):
        Options = wekatui.OptionList()
        
        # just for convenience so we don't have to keep writing Options.options
        options = Options.options
        
        options.append(wekatui.OptionFreeText('FreeText', value='', documentation="This is some documentation."))
        options.append(wekatui.OptionMultiChoice('Multichoice', choices=['Choice 1', 'Choice 2', 'Choice 3']))
        options.append(wekatui.OptionFilename('Filename', ))
        options.append(wekatui.OptionDate('Date', ))
        options.append(wekatui.OptionMultiFreeText('Multiline Text', value=''))
        options.append(wekatui.OptionMultiFreeList('Multiline List'))
        
        try:
            Options.reload_from_file('/tmp/test')
        except FileNotFoundError:
            pass        
        
        F  = wekatui.Form(name ="Welcome to Npyscreen", )

        ms = F.add(wekatui.OptionListDisplay, name="Option List",
                   values = options,
                   scroll_exit=True,
                   max_height=None)
        
        F.edit()
        
        Options.write_to_file('/tmp/test')

if __name__ == "__main__":
    App = TestApp()
    App.run()   
