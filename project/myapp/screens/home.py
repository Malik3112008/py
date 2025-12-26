from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button

class HomeScreen(BoxLayout):
    def __init__ (self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout (orientation='vertical')

        btn1 = Button(text='Tombol 1')
        btn2 = Button(text='Tombol 2')

        layout.add_widget(btn1)
        layout.add_widget(btn2)
        
        self.add_widget(layout)
    