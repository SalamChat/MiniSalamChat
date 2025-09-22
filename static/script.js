let socket;
let username = "";

function joinChat() {
    username = document.getElementById("username").value || "Аноним";
    socket = io();

    socket.emit("join", { username });

    document.getElementById("chatArea").style.display = "block";

    socket.on("new_message", (data) => {
        const container = document.getElementById("messages");
        const div = document.createElement("div");
        div.classList.add("message");
        div.innerHTML = `<b>${data.sender}</b> <span class="time">${data.time}</span>: ${data.content}`;
        container.appendChild(div);
        container.scrollTop = container.scrollHeight;
    });
}

function sendMessage() {
    const input = document.getElementById("msgInput");
    const msg = input.value;
    if (msg.trim() !== "") {
        socket.emit("send_message", { content: msg });
        input.value = "";
    }
}