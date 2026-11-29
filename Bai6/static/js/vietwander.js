document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".js-like-btn").forEach((btn) => {
        btn.addEventListener("click", () => {
            const counter = btn.querySelector(".like-count");
            if (!counter) return;
            counter.textContent = parseInt(counter.textContent, 10) + 1;
            btn.classList.remove("btn-outline-secondary");
            btn.classList.add("btn-danger");
        });
    });
});
