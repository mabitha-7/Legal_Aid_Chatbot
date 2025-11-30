document.addEventListener("DOMContentLoaded", function () {
  const lawForm = document.getElementById("lawForm");
  const responseBox = document.getElementById("response");

  lawForm.addEventListener("submit", async function (e) {
    e.preventDefault();

    const formData = new FormData(lawForm);
    const response = await fetch("/get_law_info", {
      method: "POST",
      body: formData
    });

    const data = await response.json();
    responseBox.style.display = "block";
    responseBox.innerHTML = data.response;

    // Tamil voice output
    const utter = new SpeechSynthesisUtterance(responseBox.textContent);
    utter.lang = "ta-IN";
    utter.rate = 0.9;
    utter.pitch = 1.1;
    speechSynthesis.speak(utter);
  });
});
