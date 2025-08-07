let excelData = null;

document.getElementById("upload-form").addEventListener("submit", async function(e) {
  e.preventDefault();
  const fileInput = document.getElementById("excel-file");
  const formData = new FormData();
  formData.append("file", fileInput.files[0]);

  const res = await fetch("/upload", {
    method: "POST",
    body: formData
  });

  const result = await res.json();
  appendMessage("bot", "File uploaded. You can now ask questions.");
  excelData = result;
});

function appendMessage(sender, text) {
  const msg = document.createElement("div");
  msg.className = sender;
  msg.textContent = text;
  document.getElementById("chat-box").appendChild(msg);
}

async function sendMessage() {
  const input = document.getElementById("user-input");
  const question = input.value;
  input.value = "";

  appendMessage("user", question);

  const res = await fetch("/chat", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ question })
  });

  const result = await res.json();
  appendMessage("bot", result.answer);
}
