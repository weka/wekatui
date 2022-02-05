import wekatui
import curses

class ScansSlider(wekatui.Slider):
    def translate_value(self):
        return "{:2d}".format(int(self.value))

class TitleScansSlider(wekatui.TitleSlider):
    _entry_type = ScansSlider

#class ScanRunForm(wekatui.FormBaseNew):
#    DEFAULT_LINES = 12
#    DEFAULT_COLUMNS = 50
#    SHOW_ATX = 5
#    SHOW_ATY = 3
#
#    def create(self):
#        wLoc = self.add(wekatui.TitleText, name="Location:")
#        wPasses = self.add(ScansSlider, name="Scans:", out_of=10,
#                           lowest=1, step=1)



def sliderTest(screen):
    F = wekatui.Form()
    F.add(wekatui.TitleSlider, name="Slider 1")
    F.add(wekatui.TitleSlider, color='STANDOUT', name="Slider 2")
    F.add(wekatui.Slider, name="Slider 3")
    wPasses = F.add(TitleScansSlider, name="Scans:", out_of=10,
                               lowest=1, step=1)
    
    F.edit()



if __name__ == "__main__":
	curses.wrapper(sliderTest)