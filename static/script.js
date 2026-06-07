const userList = document.getElementById("userList");

async function loadUsers() {

    const response = await fetch("/users");
    const users = await response.json();

    userList.innerHTML = "";

    users.forEach(user => {

        const statusClass =
            user.available
                ? "available"
                : "unavailable";

        const statusText =
            user.available
                ? "Available"
                : "Unavailable";

        const div = document.createElement("div");

        div.className = "user-card";

        div.innerHTML = `
            <div>
                <h3>${user.name}</h3>

                <p class="status ${statusClass}">
                    ${statusText}
                </p>
            </div>

            <label class="switch">
                <input
                    type="checkbox"
                    ${user.available ? "checked" : ""}
                    onchange="toggleUser(${user.id})"
                >

                <span class="slider"></span>
            </label>
        `;

        userList.appendChild(div);
    });
}

async function toggleUser(id) {

    await fetch(`/toggle/${id}`, {
        method: "POST"
    });

    loadUsers();
}

loadUsers();