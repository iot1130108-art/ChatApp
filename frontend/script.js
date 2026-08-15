const input = document.getElementById("messageInput");
const button = document.getElementById("sendButton");
const clearButton = document.getElementById("clearButton");
const messages = document.getElementById("messages");
const counter = document.getElementById("counter");

const isLocal = ["127.0.0.1", "localhost"].includes(window.location.hostname);
const API_URL = isLocal
    ? "http://127.0.0.1:8000"
    : "https://chatapp-api-iot1130108.onrender.com";

let sentCount = 0;

function addMessage(role, text) {
    const div = document.createElement("div");
    div.className = "message";
    div.innerText = `${role}: ${text}`;
    messages.appendChild(div);
}

async function loadMessages() {
    try {
        const response = await fetch(`${API_URL}/api/messages`);
        if (!response.ok) throw new Error("Unable to load messages");

        const history = await response.json();
        history.forEach((item) => {
            addMessage("User", item.message);
            addMessage("Server", item.reply);
        });
        sentCount = history.length;
        counter.innerText = `Messages sent: ${sentCount}`;
    } catch (error) {
        console.error(error);
    }
}

async function sendMessage() {
    const message = input.value.trim();
    if (!message) return;

    addMessage("User", message);
    input.value = "";
    button.disabled = true;
    button.innerText = "Sending...";

    try {
        const response = await fetch(`${API_URL}/api/message`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message })
        });

        if (!response.ok) throw new Error("Backend returned an error");

        const data = await response.json();
        addMessage("Server", data.reply);
        sentCount += 1;
        counter.innerText = `Messages sent: ${sentCount}`;
    } catch (error) {
        addMessage("Error", "無法連線到後端服務。請稍後再試。");
        console.error(error);
    } finally {
        button.disabled = false;
        button.innerText = "Send";
        input.focus();
    }
}

button.addEventListener("click", sendMessage);
input.addEventListener("keydown", (event) => {
    if (event.key === "Enter") sendMessage();
});
clearButton.addEventListener("click", () => {
    messages.innerHTML = '<div class="system-message">畫面訊息已清除；資料庫紀錄仍會保留。</div>';
    sentCount = 0;
    counter.innerText = "Messages sent: 0";
});

loadMessages();
