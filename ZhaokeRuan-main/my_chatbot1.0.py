import re
from datetime import datetime
from openai import OpenAI
from chatbot_base import ChatbotBase

# Parallel Universe list
universes = ['ED761', 'WV509', 'JE353', 'EE710', 'LC763', 'EO424', 'UM390', 'EG829', 'RV062', 'GZ065',
             'FQ267', 'CU834', 'YQ521', 'PO380', 'MV119', 'OY011', 'RL795', 'RA758', 'ZO150', 'AI851']

# Initialize OpenAI client
client = OpenAI(
    api_key="sk-qo7IUShi1bKon1yAnsJ3Vmc9KDwaBzMX46NnmZYecYC9AlTh",
    base_url="https://api.moonshot.cn/v1",
)


class ParallelUniverseAI(ChatbotBase):
    def __init__(self, name="Parallel Universe AI"):
        """初始化 AI 机器人"""
        super().__init__(name)
        self.time_travel_choice = None  # 用于跟踪用户选择的时间旅行方向
        self.log_file = "conversation_log.txt"  # 对话日志文件

    def log_conversation(self, user_input, ai_response):
        """将对话记录到日志文件中"""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        with open(self.log_file, 'a', encoding='utf-8') as file:
            file.write(f"——— {timestamp} ———\n")
            file.write(f"User: {user_input}\n")
            file.write(f"AI: {ai_response}\n\n")

    def welcome_message(self):
        """初次欢迎消息，欢迎用户进入平行宇宙AI聊天"""
        print(f"Hello! I am {self.name}, an AI capable of traversing parallel universes.")
        print("You can talk about the past, present, or future. I'll automatically detect the time reference.")

    def goodbye_message(self):
        """告别消息"""
        print("Goodbye! Remember, finding me in any universe is always a good choice!")

    def process_input(self, user_input):
        """处理用户输入，去除多余空格并转换为小写"""
        user_input = user_input.strip().lower()
        if user_input == "exit":
            self.conversation_is_active = False  # 结束对话
            return "exit"
        return user_input

    def generate_response(self, processed_input):
        """根据用户输入生成响应"""
        if processed_input == "exit":
            return None  # 不需要生成内容

        # 定义过去和未来的关键词列表
        past_keywords = [
            'past', 'before', 'earlier', 'ago', 'old', 'former', 'ancient', 'previous', 'yesterday', 'historical',
            'long ago', 'back in time', 'once', 'once upon a time', 'in the past', 'in ancient times', 'a long time ago'
        ]
        future_keywords = [
            'future', 'later', 'tomorrow', 'next', 'upcoming', 'soon', 'forthcoming', 'in the future', 'will',
            'next year', 'next month', 'next week', 'in a while', 'after', 'in the coming days', 'in the distant future',
            'eventually', 'later on', 'in the long run', 'on the horizon'
        ]

        # 使用正则表达式构建模式，通过列表中的关键词匹配时间
        past_pattern = r'\b(' + '|'.join(past_keywords) + r')\b'
        future_pattern = r'\b(' + '|'.join(future_keywords) + r')\b'

        if re.search(past_pattern, processed_input):
            self.time_travel_choice = "past"
        elif re.search(future_pattern, processed_input):
            self.time_travel_choice = "future"
        else:
            self.time_travel_choice = "present"

        # 根据用户选择的时间点生成不同的系统消息
        if self.time_travel_choice == "future":
            system_content = f"You are a time-traveling AI. Each time the user provides input, randomly select 5 parallel universes and describe the outcome of this event in each universe. The response format is: In XX universe, XX. The universes are selected randomly from {universes},The answer was humorous and funny."
        elif self.time_travel_choice == "past":
            system_content = f"You are a time-traveling AI. Each time the user provides input, randomly select 5 parallel universes and describe what happened before this event in each universe. The response format is: In XX universe, XX. The universes are selected randomly from {universes},The answer was humorous and funny."
        else:
            system_content = f"You are a time-traveling AI. Each time the user provides input, The format of the answer is, XXXX in your universe, but in the XX universe, it is XXXX. XX universes are selected randomly from {universes}One of them."

        # 输出消息：正在穿越宇宙，请稍等...
        print("Travelling through universes, please wait...")
        # 调用 OpenAI API 生成响应
        try:
            completion = client.chat.completions.create(
                model="moonshot-v1-8k",
                messages=[{
                    "role": "system", "content": system_content
                }, {
                    "role": "user", "content": processed_input
                }],
                temperature=0.3,
            )
            return completion.choices[0].message.content
        except Exception as e:
            return f"Sorry, I encountered an issue while fetching the response: {e}"

    def interact_with_user(self):
        """主要交互逻辑，持续与用户对话直到结束"""
        self.welcome_message()

        while self.conversation_is_active:
            user_input = self.receive_input()
            processed_input = self.process_input(user_input)
            if processed_input == "exit":
                self.goodbye_message()
                break
            response = self.generate_response(processed_input)
            if response:
                print(f"{self.name}: {response}")
                self.log_conversation(user_input, response)  # 记录对话
