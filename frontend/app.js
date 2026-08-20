const classSelect = document.getElementById("class");
const subjectSelect = document.getElementById("subject");
const questionInput = document.getElementById("question");
const sendButton = document.getElementById("sendButton");
const messages = document.getElementById("chatArea");

const API_URL = "http://127.0.0.1:8000/chat/";

sendButton.addEventListener("click", sendMessage);

questionInput.addEventListener("keydown", function (e) {
    if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});

async function sendMessage() {
    const question = questionInput.value.trim();

    if (!question) return;

    addMessage(question, "user");

    questionInput.value = "";

    addTypingIndicator();

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                class_name: classSelect.value,
                subject: subjectSelect.value,
                question: question,
            }),
        });

        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }

        const data = await response.json();

        removeTypingIndicator();

        addMessage(data.answer, "bot", data.sources || []);

    } catch (error) {
        removeTypingIndicator();

        addMessage(
            "Unable to connect to the AI Tutor.",
            "bot"
        );

        console.error(error);
    }
}

function addMessage(text, sender, sources = []) {
    const message = document.createElement("div");

    message.className = `message ${sender}`;

    let html = `<div class="bubble">${text}</div>`;

    if (sources.length > 0) {
        html += `<div class="sources"><strong>Sources</strong><ul>`;

        sources.forEach(source => {
            html += `<li>${source.book} — Page ${source.page}</li>`;
        });

        html += `</ul></div>`;
    }

    message.innerHTML = html;

    messages.appendChild(message);

    messages.scrollTop = messages.scrollHeight;
}

function addTypingIndicator() {
    const typing = document.createElement("div");

    typing.id = "typing";
    typing.className = "message bot";

    typing.innerHTML = `
        <div class="bubble">
            Thinking...
        </div>
    `;

    messages.appendChild(typing);

    messages.scrollTop = messages.scrollHeight;
}

function removeTypingIndicator() {
    const typing = document.getElementById("typing");

    if (typing) {
        typing.remove();
    }
}