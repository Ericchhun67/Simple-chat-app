

const socket = io();


// Grab elements from index.html
const chatform = document.getElementById('chat-form');
const messageInput = document.getElementById('message-input');
const messagesdiv = document.getElementById('messages');


// handle form submission(sending a message)
chatform.addEventListener('submit', (e) => {
    e.preventDefault(); // prevent page refresh
    
    const msg = messageInput.value; // get message text
    
    if (msg.trim() !== " " ){
        // send message event to server
        socket.send(msg);
        
        
        
    }
});

socket.on('message', (msg) => {
    // Create a new message element
    const newMsg = document.createElement('div');
    newMsg.classList.add('message');
    newMsg.innerText = msg;

    // Append message to chat
    messagesDiv.appendChild(newMsg);

    // Auto-scroll to the bottom
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
});