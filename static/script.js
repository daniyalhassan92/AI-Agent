const inputBox = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");
const chatBox = document.getElementById("chat-box");

async function sendMessage() {
    const message = inputBox.value.trim();
    if (!message) return;

    appendMessage("user", message);
    inputBox.value = "";

    const response = await fetch("/send_message", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message })
    });

    const data = await response.json();
    appendMessage("bot", data.reply);
}

function appendMessage(sender, text) {
    const div = document.createElement("div");
    div.className = `message ${sender}`;
    div.innerText = text;
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}

sendBtn.addEventListener("click", sendMessage);
inputBox.addEventListener("keypress", (e) => {
    if (e.key === "Enter") sendMessage();
});
