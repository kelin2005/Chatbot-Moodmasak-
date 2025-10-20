"""
Test Human-Like Conversation
Simulasi percakapan seperti yang user alami
"""

from chatbot import MoodMasakChatbot

# Initialize chatbot
bot = MoodMasakChatbot()

# Simulasi percakapan user
conversation = [
    "mood kan lagi sedih karena sakit rekomendasi makanan dong",
    "mau rekomendasi menu lain",
    "resep soto ayam dong",
    "soto ayam kok ayam geprek sih",
    "haha",
    "makasih ya",
]

print("=" * 60)
print("TEST HUMAN-LIKE CONVERSATION")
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
