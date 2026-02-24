# -*- coding: utf-8 -*-
"""
Telegram Bot Module
وحدة إرسال التنبيهات عبر التليغرام
"""
import telebot
from datetime import datetime
from config import BOT_TOKEN, CHAT_ID

class TelegramNotifier:
    """Handles Telegram notifications for theft alerts"""
    
    def __init__(self):
        self.bot = None
        self.last_alert_time = 0
        self._initialize_bot()
    
    def _initialize_bot(self):
        """Initialize Telegram bot"""
        try:
            if BOT_TOKEN and BOT_TOKEN != 'your_bot_token_here':
                self.bot = telebot.TeleBot(BOT_TOKEN)
                print("Telegram bot initialized successfully")
            else:
                print("Warning: Telegram bot not configured")
        except Exception as e:
            print(f"Error initializing Telegram bot: {e}")
            self.bot = None
    
    def send_alert(self, message: str, cooldown: int = 30) -> bool:
        """
        Send alert message via Telegram
        
        Args:
            message: Alert message
            cooldown: Minimum seconds between alerts
        
        Returns:
            True if message sent successfully
        """
        if not self.bot:
            return False
        
        current_time = datetime.now().timestamp()
        if current_time - self.last_alert_time < cooldown:
            return False
        
        try:
            self.bot.send_message(CHAT_ID, message)
            self.last_alert_time = current_time
            print(f"Telegram alert sent: {message[:50]}...")
            return True
        except Exception as e:
            print(f"Error sending Telegram message: {e}")
            return False
    
    def send_theft_alert(self, additional_info: str = "") -> bool:
        """
        Send formatted theft alert
        
        Args:
            additional_info: Extra information about the incident
        
        Returns:
            True if message sent successfully
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        message = f"""⚠️ تنبيه أمني ⚠️
        
🕵️ تم اكتشاف سرقة محتملة!

📅 الوقت: {timestamp}
📍 الموقع: محل الذهب

💬 الحالة: {additional_info}

⚠️ يرجى التحقق فوراً!"""
        
        return self.send_alert(message)


def get_chat_id():
    """
    Utility to get your Telegram Chat ID
    Run this function and send any message to your bot
    """
    if not BOT_TOKEN:
        print("Please set BOT_TOKEN in .env file")
        return
    
    bot = telebot.TeleBot(BOT_TOKEN)
    print("Bot is running... Send any message to your bot to get your Chat ID")
    
    @bot.message_handler(func=lambda message: True)
    def echo_all(message):
        chat_id = message.chat.id
        print(f"Your Chat ID: {chat_id}")
        bot.reply_to(message, f"Your Chat ID: {chat_id}")
    
    bot.polling()


if __name__ == "__main__":
    get_chat_id()
