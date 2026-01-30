// API Configuration
const API_BASE_URL = 'http://localhost:5000/api';
let userId = 'user_' + Math.random().toString(36).substr(2, 9);

// DOM Elements
const chatMessages = document.getElementById('chatMessages');
const messageInput = document.getElementById('messageInput');
const chatForm = document.getElementById('chatForm');
const domainTitle = document.getElementById('domain-title');
const domainBadge = document.getElementById('domain-badge');
const sendButton = document.querySelector('.send-button');

// Initialize chatbot
document.addEventListener('DOMContentLoaded', () => {
    loadConfig();
    messageInput.focus();
});

/**
 * Load configuration from backend
 */
async function loadConfig() {
    try {
        const response = await fetch(`${API_BASE_URL}/config`);
        const data = await response.json();
        
        // Set domain type in UI
        const domainType = data.domain_type;
        setDomainUI(domainType);
        
        // Apply theme
        document.body.className = domainType.toLowerCase().replace('_', '-');
    } catch (error) {
        console.error('Failed to load config:', error);
        setDomainUI('dental_clinic'); // Default fallback
    }
}

/**
 * Set UI based on domain type
 */
function setDomainUI(domainType) {
    const titleMap = {
        'dental_clinic': 'Dental Clinic Assistant',
        'web_shop': 'Customer Service Assistant'
    };
    
    domainTitle.textContent = titleMap[domainType] || 'Chatbot Assistant';
    domainBadge.textContent = domainType.replace('_', ' ');
}

/**
 * Send message to chatbot
 */
async function sendMessage(event) {
    event.preventDefault();
    
    const message = messageInput.value.trim();
    if (!message) return;
    
    // Disable send button
    sendButton.disabled = true;
    messageInput.disabled = true;
    
    // Add user message to chat
    addMessageToChat(message, 'user');
    
    // Clear input
    messageInput.value = '';
    
    // Show loading indicator
    const loadingId = showLoadingIndicator();
    
    try {
        const response = await fetch(`${API_BASE_URL}/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                message: message,
                user_id: userId
            })
        });
        
        // Remove loading indicator
        removeLoadingIndicator(loadingId);
        
        if (!response.ok) {
            const errorData = await response.json();
            addMessageToChat(
                `Error: ${errorData.error || 'Something went wrong'}`,
                'error'
            );
            return;
        }
        
        const data = await response.json();
        addMessageToChat(data.message, 'assistant');
        
    } catch (error) {
        removeLoadingIndicator(loadingId);
        console.error('Error sending message:', error);
        addMessageToChat(
            'Failed to connect to the server. Please check if the backend is running.',
            'error'
        );
    } finally {
        // Enable send button
        sendButton.disabled = false;
        messageInput.disabled = false;
        messageInput.focus();
    }
}

/**
 * Add message to chat display
 */
function addMessageToChat(text, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    // Escape HTML to prevent XSS
    const escapeHtml = (text) => {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    };
    
    // Convert URLs to clickable links
    const linkifyText = (text) => {
        const urlRegex = /(https?:\/\/[^\s]+)/g;
        return escapeHtml(text).replace(urlRegex, '<a href="$1" target="_blank">$1</a>');
    };
    
    // Convert line breaks
    const formattedText = linkifyText(text).replace(/\n/g, '<br>');
    
    const paragraph = document.createElement('p');
    paragraph.innerHTML = formattedText;
    contentDiv.appendChild(paragraph);
    
    messageDiv.appendChild(contentDiv);
    chatMessages.appendChild(messageDiv);
    
    // Scroll to bottom
    scrollToBottom();
}

/**
 * Show loading indicator
 */
function showLoadingIndicator() {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message assistant-message';
    messageDiv.id = 'loading-' + Date.now();
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.style.padding = '14px 18px';
    
    const loadingDiv = document.createElement('div');
    loadingDiv.className = 'loading';
    
    for (let i = 0; i < 3; i++) {
        const dot = document.createElement('span');
        loadingDiv.appendChild(dot);
    }
    
    contentDiv.appendChild(loadingDiv);
    messageDiv.appendChild(contentDiv);
    chatMessages.appendChild(messageDiv);
    scrollToBottom();
    
    return messageDiv.id;
}

/**
 * Remove loading indicator
 */
function removeLoadingIndicator(loadingId) {
    const loadingElement = document.getElementById(loadingId);
    if (loadingElement) {
        loadingElement.remove();
    }
}

/**
 * Clear conversation history
 */
async function clearHistory() {
    if (!confirm('Are you sure you want to clear the conversation history?')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE_URL}/clear-history`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                user_id: userId
            })
        });
        
        if (response.ok) {
            // Clear chat messages except welcome message
            chatMessages.innerHTML = `
                <div class="message assistant-message">
                    <div class="message-content">
                        <p>Hello! I'm here to help. Ask me anything about our services.</p>
                    </div>
                </div>
            `;
            messageInput.focus();
        } else {
            alert('Failed to clear history');
        }
    } catch (error) {
        console.error('Error clearing history:', error);
        alert('Failed to clear history');
    }
}

/**
 * Scroll chat to bottom
 */
function scrollToBottom() {
    setTimeout(() => {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }, 0);
}

/**
 * Handle Enter key to send message
 */
messageInput.addEventListener('keypress', (event) => {
    if (event.key === 'Enter' && !event.shiftKey) {
        event.preventDefault();
        if (!sendButton.disabled) {
            chatForm.dispatchEvent(new Event('submit'));
        }
    }
});
