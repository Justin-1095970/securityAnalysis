const showModalButton = document.getElementById("promptmodal_bttn");
const closeModalButton = document.getElementById("closemodal_bttn");
const modal = document.getElementById("promptmodal")


showModalButton.addEventListener("click", () => {
    modal.showModal()
    })

closeModalButton.addEventListener('click', () => {
    modal.classList.remove("open")
})