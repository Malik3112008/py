from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button

class NavBar(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self. size_hint = (1, 0.1)
        self.spacing = 10

        self.home_btn = Button(text='Home')
        self.settings_btn = Button(text='Settings')

        self.add_widget(self.home_btn)
        self.add_widget(self.settings_btn)