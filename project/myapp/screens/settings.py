from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.togglebutton import ToggleButton
from kivy.uix.slider import Slider
from kivy.uix.button import Button
from kivy.logger import Logger

class SettingsScreen(BoxLayout):
    def __init__(self, **kwargs):
        try:
            super().__init__(**kwargs)
            self.orientation = 'vertical'
            self.spacing = 20
            self.padding = 30 

            self._setup_ui()

        except Exception as e :
            Logger.error(f'SettingScreen: Error in initialization = {str(e)}')
            raise

        def _setup_ui(self):
            """Setup all UI components"""
            try:
                self.header = Label(text='pengaturan Aplikasi', font_size=24, size_hint=(1,0.1))
                self.add_widget(self.header)
                self._setup_theme_controls()
                self._setup_volume_control()
                self._setup_back_button()
            except Exception as e:
                Logger.error(f'SettingsScreen: Error setting up UI - {str(e)}')
                raise

        def _setup_theme_controls(self):
            self.theme_label = Label(text='Tema Aplikasi:', size_hint=(1, 0.1))
            self.add_widget(self.theme_label)
            
            self.theme_toggle = ToggleButton(text='Mode Gelap', group='theme', size_hint=(0.5, 0.1))
            self.theme_toggle.bind(on_press=self.change_theme)
            self.add_widget(self.theme_toggle)

        def _setup_volume_controls(self):
            self.volume_label = Label(text='Volume:', size_hint=(1, 0.1))
            self.add_widget(self.volume_label)
            
            self.volume_slider = Slider(min=0, max=100, value=50, size_hint=(1, 0.1))
            self.volume_slider.bind(value=self.on_volume_change)
            self.add_widget(self.volume_slider)

        def _setup_back_button(self):
            self.back_button = Button(text='Kembali ke Home', size_hint=(0.5, 0.1))
            self.back_button.bind(on_press=self.go_back)
            self.add_widget(self.back_button)

        def change_theme(self, instance):
            try:
                if instance.state == 'down':
                    Logger.info("Settings: Dark mode enabled")
                else:
                    Logger.info("Settings: Light mode enabled")
            except Exception as e:
                Logger.error(f'SettingsScreen: Error changing theme - {str(e)}')

        def on_volume_change(self, instance, value):
            try:
                Logger.info(f"Settings: Volume changed to {int(value)}%")
            except Exception as e:
                Logger.error(f'SettingsScreen: Error changing volume - {str(e)}')

        def go_back(self, instance):
            try:
                Logger.info("Settings: Navigating back to home")
                # Implement actual navigation logic here
            except Exception as e:
                Logger.error(f'SettingsScreen: Error going back - {str(e)}')