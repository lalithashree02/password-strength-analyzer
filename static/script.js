const passwordInput = document.getElementById("passwordInput");
const togglePassword = document.getElementById("togglePassword");
const strengthLabel = document.getElementById("strengthLabel");
const meterFill = document.getElementById("meterFill");
const checkList = document.getElementById("checkList");
const suggestionList = document.getElementById("suggestionList");
const entropyValue = document.getElementById("entropyValue");
let debounceTimer;

function showMessage(element, message) {
  element.innerHTML = "";
  const li = document.createElement("li");
  li.className = "empty-state";
  li.textContent = message;
  element.appendChild(li);
}

async function analyzePassword() {
  const password = passwordInput.value;
  if (!password) {
    strengthLabel.textContent = "Waiting for input";
    strengthLabel.className = "strength-label neutral";
    meterFill.style.width = "0%";
    checkList.innerHTML = "";
    suggestionList.innerHTML = "";
    showMessage(checkList, "Your password checks will appear here.");
    showMessage(suggestionList, "Enter a password to receive recommendations.");
    entropyValue.textContent = "— bits";
    return;
  }

  try {
    const response = await fetch("/api/analyze", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({password})
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Analysis failed.");

    strengthLabel.textContent = result.strength;
    strengthLabel.className = "strength-label " + result.strength.toLowerCase().replace(" ", "-");
    meterFill.style.width = result.score + "%";
    const colors = {Weak:"#ff6e83", Fair:"#f5c66b", Strong:"#4ce0a1", "Very Strong":"#4ce0d2", "Not rated":"#64748b"};
    meterFill.style.background = colors[result.strength] || "#64748b";

    checkList.innerHTML = "";
    result.checks.forEach(check => {
      const li = document.createElement("li");
      li.className = check.passed ? "passed" : "failed";
      const icon = document.createElement("span");
      icon.className = "check-icon";
      icon.textContent = check.passed ? "✓" : "○";
      const text = document.createElement("span");
      text.textContent = check.label;
      li.append(icon, text);
      checkList.appendChild(li);
    });

    suggestionList.innerHTML = "";
    result.suggestions.forEach(suggestion => {
      const li = document.createElement("li");
      li.textContent = suggestion;
      suggestionList.appendChild(li);
    });
    entropyValue.textContent = result.entropy + " bits";
  } catch (error) {
    showMessage(suggestionList, error.message);
  }
}

passwordInput.addEventListener("input", () => {
  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(analyzePassword, 180);
});

togglePassword.addEventListener("click", () => {
  const hidden = passwordInput.type === "password";
  passwordInput.type = hidden ? "text" : "password";
  togglePassword.textContent = hidden ? "HIDE" : "SHOW";
  togglePassword.setAttribute("aria-label", hidden ? "Hide password" : "Show password");
});

const lengthRange = document.getElementById("lengthRange");
const lengthValue = document.getElementById("lengthValue");
lengthRange.addEventListener("input", () => lengthValue.textContent = lengthRange.value);

document.getElementById("generateBtn").addEventListener("click", async () => {
  const button = document.getElementById("generateBtn");
  button.disabled = true;
  button.textContent = "Generating...";
  try {
    const response = await fetch("/api/generate", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({length: Number(lengthRange.value)})
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Could not generate password.");
    document.getElementById("generatedPassword").textContent = result.password;
    document.getElementById("generatedWrap").classList.remove("hidden");
    document.getElementById("copyStatus").textContent = "";
  } catch (error) {
    document.getElementById("copyStatus").textContent = error.message;
  } finally {
    button.disabled = false;
    button.textContent = "✦ Generate secure password";
  }
});

document.getElementById("copyBtn").addEventListener("click", async () => {
  const value = document.getElementById("generatedPassword").textContent;
  const status = document.getElementById("copyStatus");
  try {
    await navigator.clipboard.writeText(value);
    status.textContent = "Copied to clipboard.";
  } catch {
    status.textContent = "Clipboard access unavailable. Select and copy the password manually.";
  }
});
