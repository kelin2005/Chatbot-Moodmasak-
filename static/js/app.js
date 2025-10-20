const chatMessages = document.getElementById('chatMessages');
const chatForm = document.getElementById('chatForm');
const messageInput = document.getElementById('messageInput');
const resetBtn = document.getElementById('resetBtn');

function addMessage(text, isUser = false) {
    const div = document.createElement('div');
    div.className = isUser ? 'user-msg' : 'bot-msg';
    
    if (isUser) {
        div.innerHTML = `<strong>Kamu:</strong> ${text}`;
    } else {
        div.innerHTML = `<strong>MoodMasak:</strong> ${text.replace(/\n/g, '<br>')}`;
    }
    
    chatMessages.appendChild(div);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

async function sendMessage(message) {
    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: message })
        });
        
        const data = await response.json();
        
        if (data.error) {
            addMessage('Error: ' + data.error);
        } else {
            addMessage(data.response);
        }
    } catch (error) {
        addMessage('Gagal mengirim pesan. Coba lagi.');
    }
}

chatForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const message = messageInput.value.trim();
    if (!message) return;
    
    addMessage(message, true);
    messageInput.value = '';
    
    await sendMessage(message);
});

resetBtn.addEventListener('click', async () => {
    if (!confirm('Reset percakapan?')) return;
    
    try {
        await fetch('/api/reset', { method: 'POST' });
        chatMessages.innerHTML = '<div class="bot-msg"><strong>MoodMasak:</strong> Percakapan direset. Ceritakan mood kamu! 😊</div>';
    } catch (error) {
        addMessage('Gagal reset percakapan.');
    }
});

messageInput.focus();
