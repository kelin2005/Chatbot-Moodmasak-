"""
Test Conversational Responses
"""

from chatbot import MoodMasakChatbot

# Initialize chatbot
bot = MoodMasakChatbot()

# Test cases
test_inputs = [
    "Halo",
    "Aku lagi bete nih",
    "Lagi hujan deras",
    "Pengen masak ayam",
    "Aku lagi lapar banget",
    "Gimana kabarnya?",
]

print("=" * 60)
print("TEST CONVERSATIONAL RESPONSES")
print("=" * 60)

for user_input in test_inputs:
    print(f"\n👤 User: {user_input}")
    response = bot.generate_response(user_input)
    print(f"🤖 Bot: {response}")
    print("-" * 60)
