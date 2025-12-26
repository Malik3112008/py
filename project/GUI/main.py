from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button

class MyApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', spacing=10, padding=10)
        
        btn1 = Button(text='Tombol 1')
        btn2 = Button(text='Tombol 2')
        btn3 = Button(text='Tombol 3')
        
        layout.add_widget(btn1)
        layout.add_widget(btn2)
        layout.add_widget(btn3)
        
        return layout

MyApp().run()