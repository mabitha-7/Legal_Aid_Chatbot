function speakTamilText(text) {
  // Remove emojis and line breaks
  const cleanText = text.replace(/[📜📖📞➡️👤]/g, '').replace(/\n+/g, '. ');

  // Stop any ongoing speech
  window.speechSynthesis.cancel();

  const waitForVoices = new Promise(resolve => {
    let voices = window.speechSynthesis.getVoices();
    if (voices.length !== 0) resolve(voices);
    else window.speechSynthesis.onvoiceschanged = () => resolve(window.speechSynthesis.getVoices());
  });

  waitForVoices.then(voices => {
    const tamilVoice = voices.find(v => v.lang === "ta-IN" || v.name.toLowerCase().includes("tamil"));
    if (!tamilVoice) {
      console.warn("⚠️ Tamil voice not found!");
      return;
    }
    const utterance = new SpeechSynthesisUtterance(cleanText);
    utterance.lang = "ta-IN";
    utterance.voice = tamilVoice;
    utterance.rate = 0.9;
    utterance.pitch = 1.1;
    utterance.volume = 1;
    window.speechSynthesis.speak(utterance);
  });
}

function sendMessage() {
  const input = document.getElementById("user-input");
  const chatBox = document.getElementById("chat-box");
  const userMessage = input.value.trim();

  if (userMessage === "") return;

  // Show user text
  const userDiv = document.createElement("div");
  userDiv.className = "user";
  userDiv.innerHTML = "👤 " + userMessage;
  chatBox.appendChild(userDiv);
  input.value = "";

  // Send to Flask backend
  fetch("/get_answer", {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: "message=" + encodeURIComponent(userMessage)
  })
  .then(response => response.json())
  .then(data => {
    const botDiv = document.createElement("div");
    botDiv.className = "bot";
    botDiv.innerHTML = "<b>Lawmate:</b> " + data.response.replace(/\n/g, "<br>");
    chatBox.appendChild(botDiv);
    chatBox.scrollTop = chatBox.scrollHeight;

    // Speak the Tamil response
    speakTamilText(data.response);
  })
  .catch(error => console.error("Error:", error));
}
