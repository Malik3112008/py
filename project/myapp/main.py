from kivy.app import App
from kivy.uix.screenmanager import ScreenManager
from screens.home import HomeScreen
from screens.settings import SettingsScreen

class MyApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(HomeScreen())  # Sekarang bisa menggunakan name
        sm.add_widget(SettingsScreen)
        return sm

if __name__ == '__main__':
    MyApp().run()