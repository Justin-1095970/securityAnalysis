document.addEventListener("DOMContentLoaded", () => {
    const detailsModal = document.getElementById("detailsModal");
    const closeDetailsModal = document.getElementById("closeDetailsModal");

    document.querySelectorAll(".openDetailsModal").forEach(button => {
        button.addEventListener("click", () => {
        document.getElementById("questionText").textContent = button.dataset.question;
        document.getElementById("questionID").textContent = button.dataset.question;
        document.getElementById("answerText").textContent = button.dataset.question;
        document.getElementById("subjectText").textContent = button.dataset.question;
        document.getElementById("levelText").textContent = button.dataset.question;
        document.getElementById("yearText").textContent = button.dataset.question;

        detailsModal.showModal()

        });
    });
    closeDetailsModal.addEventListener("click", () => {
        detailsModal.close();
    });
});