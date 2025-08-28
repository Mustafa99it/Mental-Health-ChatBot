document.addEventListener("DOMContentLoaded", function () {
  const chatForm = document.getElementById('chat-form');
  const typingIndicator = document.getElementById('typing-indicator');

  if (chatForm) {
    chatForm.addEventListener('submit', function (event) {
      event.preventDefault(); // نوقف الإرسال المؤقت

      if (typingIndicator) {
        typingIndicator.style.display = 'block'; // نظهر الكتابة
      }

      setTimeout(() => {
        chatForm.submit(); // نُرسل النموذج بعد نصف ثانية
      }, 500);
    });
  }

  const chatWindow = document.getElementById('chat-window');
  if (chatWindow) {
    chatWindow.scrollTop = chatWindow.scrollHeight; // تمرير لأسفل تلقائي
  }
});
