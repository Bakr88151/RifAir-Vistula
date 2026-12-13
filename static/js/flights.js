
document.addEventListener("DOMContentLoaded", function () {

    const bookButtons = document.querySelectorAll(".book-button");

    bookButtons.forEach(button => {

        button.addEventListener("click", function () {

            const flightId = this.dataset.flightId;

            const card = this.closest(".flight-card");
            const passengerSelect = card.querySelector(".flight-passengers");

            const passengers = passengerSelect.value;

        });

    });

});
