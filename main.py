
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.properties import StringProperty
import jdatetime
from workday_calculator import add_working_days, get_formatted_date, is_working_day

Window.size = (360, 640)

KV = '''
ScreenManager:
    MainScreen:

<MainScreen>:
    name: 'main'
    canvas.before:
        Rectangle:
            source: 'assets/mohasebe.jpg'
            pos: self.pos
            size: self.size
    BoxLayout:
        orientation: 'vertical'
        padding: dp(16)
        spacing: dp(12)

        Label:
            size_hint_y: None
            height: dp(40)
            text: 'محاسبه رأس تحویل کالا'
            font_size: '20sp'
            halign: 'center'
            valign: 'middle'
            text_size: self.size

        BoxLayout:
            orientation: 'vertical'
            size_hint_y: None
            height: dp(90)
            Label:
                text: 'تاریخ (فرمت yyyymmdd)'
                size_hint_y: None
                height: dp(24)
                halign: 'right'
                text_size: self.size
            TextInput:
                id: start_date
                hint_text: 'مثال: 14040101'
                multiline: False
                halign: 'right'
                write_tab: False

        BoxLayout:
            orientation: 'vertical'
            size_hint_y: None
            height: dp(90)
            Label:
                text: 'تعداد روز کاری'
                size_hint_y: None
                height: dp(24)
                halign: 'right'
                text_size: self.size
            TextInput:
                id: days_to_add
                input_filter: 'int'
                multiline: False
                halign: 'right'
                write_tab: False

        Button:
            text: 'محاسبه کن'
            size_hint_y: None
            height: dp(48)
            on_release: root.calculate()

        Label:
            id: result_label
            text: root.result_text
            halign: 'right'
            valign: 'middle'
            text_size: self.size
'''

class MainScreen(Screen):
    result_text = StringProperty('')

    def calculate(self):
        start_date = self.ids.start_date.text.strip()
        days_text = self.ids.days_to_add.text.strip() or '0'
        try:
            days = int(days_text)
        except ValueError:
            self.result_text = 'تعداد روز نامعتبر است.'
            return
        try:
            start_dt = jdatetime.datetime.strptime(start_date, '%Y%m%d')
        except Exception:
            self.result_text = 'فرمت تاریخ اشتباه است. مثال: 14040101'
            return
        end_dt = add_working_days(start_dt, days)
        self.result_text = 'تاریخ محاسبه شده:\n' + get_formatted_date(end_dt)

class RootApp(App):
    def build(self):
        Builder.load_string(KV)
        sm = ScreenManager()
        sm.add_widget(MainScreen(name='main'))
        return sm

if __name__ == '__main__':
    RootApp().run()
