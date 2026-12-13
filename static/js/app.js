
const chatWindow = document.getElementById("chatWindow");
const chatMessages = document.getElementById("chatMessages");
const chatTitle = document.getElementById("chatTitle");
const userInput = document.getElementById("userInput");
const chatSuggestions = document.getElementById("chatSuggestions");

let currentBot = "campus";

const botSettings = {
    campus: {
        title: "Campus Assistant",
        welcome: "Welcome to Campus Assistant! Ask me about academic blocks, buildings, grounds, cafes, gardens, hostels and other campus facilities.",
        suggestions: [
            "Show all facilities",
            "Academic blocks",
            "Sports grounds",
            "Campus cafes",
            "Gardens"
        ]
    },

    courses: {
        title: "Courses Assistant",
        welcome: "Welcome to Courses Assistant! Ask me about programmes, duration, departments, eligibility and course descriptions.",
        suggestions: [
            "Show all courses",
            "Tell me about MCA",
            "MBA eligibility",
            "Course departments"
        ]
    },

    faculty: {
        title: "Faculty Assistant",
        welcome: "Welcome to Faculty Assistant! First select a department, then ask about individual teacher profiles.",
        suggestions: [
            "Show faculty",
            "Computer Science",
            "AI and Data Science",
            "Business Management",
            "Biotechnology"
        ]
    }
};


// OPEN CHAT
function openChat(bot = "campus") {

    chatWindow.classList.add("active");

    switchBot(bot);
}


// CLOSE CHAT
function closeChat() {
    chatWindow.classList.remove("active");
}


// TOGGLE CHAT
function toggleChat() {

    if (chatWindow.classList.contains("active")) {
        closeChat();
    } else {
        openChat(currentBot);
    }
}


// CHANGE CHATBOT
function switchBot(bot) {

    currentBot = bot;

    chatTitle.textContent = botSettings[bot].title;

    document.querySelectorAll(".bot-tab").forEach(tab => {

        tab.classList.toggle(
            "active",
            tab.dataset.bot === bot
        );

    });

    chatMessages.innerHTML = "";

    addMessage(botSettings[bot].welcome, "bot");

    showSuggestions();
}


// SHOW SUGGESTIONS
function showSuggestions() {

    chatSuggestions.innerHTML = "";

    botSettings[currentBot].suggestions.forEach(question => {

        const button = document.createElement("button");

        button.textContent = question;

        button.onclick = () => {
            userInput.value = question;
            sendMessage();
        };

        chatSuggestions.appendChild(button);

    });
}


// ADD MESSAGE
function addMessage(text, type) {

    const div = document.createElement("div");

    div.className = "message " +
        (type === "user" ? "user-message" : "bot-message");

    div.textContent = text;

    chatMessages.appendChild(div);

    chatMessages.scrollTop = chatMessages.scrollHeight;
}


// SEND MESSAGE TO PYTHON
async function sendMessage() {

    const question = userInput.value.trim();

    if (!question) return;

    addMessage(question, "user");

    userInput.value = "";

    const loading = document.createElement("div");

    loading.className = "message bot-message";
    loading.textContent = "Searching information...";

    chatMessages.appendChild(loading);

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: question,
                bot: currentBot
            })

        });

        if (!response.ok) {
            throw new Error("Unable to process request");
        }

        const data = await response.json();

        loading.textContent = data.reply;

    } catch (error) {

        loading.textContent =
            "Unable to connect to the chatbot. Please try again.";

    }

    chatMessages.scrollTop = chatMessages.scrollHeight;
}


// ENTER KEY
userInput.addEventListener("keydown", function(event) {

    if (event.key === "Enter") {
        sendMessage();
    }

});
