"""
Test Natural Chat - Simulasi percakapan natural
"""

from chatbot import MoodMasakChatbot

# Initialize chatbot
bot = MoodMasakChatbot()

# Simulasi percakapan natural
conversation = [
    "halo",
    "spill yang berkuah boleh gak",
    "yang nasi ada?",
    "pengen ayam dong",
]

print("=" * 60)
print("TEST NATURAL CONVERSATION")
print("=" * 60)

for user_input in conversation:
    print(f"\n{'='*60}")
    print(f"USER: {user_input}")
    print(f"{'='*60}")
    response = bot.generate_response(user_input)
    print(f"BOT: {response}")

print("\n" + "=" * 60)
print("TEST SELESAI")
print("=" * 60)
