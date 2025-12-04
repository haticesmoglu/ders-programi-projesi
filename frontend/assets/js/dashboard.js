const API_BASE_URL = "http://127.0.0.1:8000/api";

document.addEventListener("DOMContentLoaded", async () => {
    const role = sessionStorage.getItem("role");

    if (!role) {
        window.location.href = "index.html";
        return;
    }

    const title = document.getElementById("dashboard-title");
    const message = document.getElementById("dashboard-message");

    title.textContent = role.toUpperCase() + " PANELİ";

    const res = await fetch(`${API_BASE_URL}/dashboard/${role}`);
    const data = await res.json();

    message.textContent = data.msg;

    document.getElementById("logout-btn").onclick = () => {
        sessionStorage.clear();
        window.location.href = "index.html";
    };
});
