const API_BASE_URL = "http://127.0.0.1:8000/api";

/* LOGIN PAGE */
document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("loginForm");
    if (form) {
        form.addEventListener("submit", handleLogin);
    }
});

async function handleLogin(e) {
    e.preventDefault();

    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;
    const msg = document.getElementById("login-message");

    msg.textContent = "";

    try {
        const res = await fetch(`${API_BASE_URL}/login`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ email, password })
        });

        const data = await res.json();

        if (!res.ok) {
            msg.textContent = data.detail || "Giriş başarısız.";
            return;
        }

        sessionStorage.setItem("role", data.role);

        window.location.href = "dashboard.html";

    } catch (err) {
        msg.textContent = "Sunucuya bağlanılamadı.";
    }
}
