from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView

class ChatApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        self.chat_history = Label(
            text="AI Chatbot Sedia Bermula...\n", 
            size_hint_y=None, 
            halign='left', 
            valign='top'
        )
        self.chat_history.bind(texture_size=self.chat_history.setter('size'))
        
        scroll = ScrollView(size_hint=(1, 0.8))
        scroll.add_widget(self.chat_history)
        layout.add_widget(scroll)
        
        self.user_input = TextInput(
            hint_text="Taip mesej anda di sini...", 
            size_hint=(1, 0.1), 
            multiline=False
        )
        layout.add_widget(self.user_input)
        
        send_btn = Button(text="Hantar", size_hint=(1, 0.1))
        send_btn.bind(on_press=self.send_message)
        layout.add_widget(send_btn)
        
        return layout

    def send_message(self, instance):
        user_text = self.user_input.text.strip()
        if user_text:
            self.chat_history.text += f"\nAnda: {user_text}"
            ai_response = f"Balasan AI untuk: {user_text}"
            self.chat_history.text += f"\nAI: {ai_response}\n"
            self.user_input.text = ""

if __name__ == '__main__':
    ChatApp().run()
