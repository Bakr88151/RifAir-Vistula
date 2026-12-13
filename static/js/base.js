
document.addEventListener("DOMContentLoaded", () => {
    const navToggle = document.querySelector(".nav-toggle");
    const mainNav = document.querySelector(".main-nav");

    if (!navToggle || !mainNav) return;

    // Open and close the mobile navigation
    function closeMenu() {
        mainNav.classList.remove("active");
        navToggle.setAttribute("aria-expanded", "false");
    }

    function toggleMenu() {
        const isOpen = mainNav.classList.toggle("active");
        navToggle.setAttribute("aria-expanded", String(isOpen));
    }

    navToggle.addEventListener("click", toggleMenu);

    // Close menu after selecting a navigation link
    mainNav.querySelectorAll("a").forEach(link => {
        link.addEventListener("click", closeMenu);
    });

    // Close menu when clicking outside the navigation
    document.addEventListener("click", event => {
        const clickedInsideNav = mainNav.contains(event.target);
        const clickedToggle = navToggle.contains(event.target);

        if (!clickedInsideNav && !clickedToggle) {
            closeMenu();
        }
    });

    // Close menu with Escape
    document.addEventListener("keydown", event => {
        if (event.key === "Escape") {
            closeMenu();
        }
    });

    // Reset mobile menu when returning to desktop width
    window.addEventListener("resize", () => {
        if (window.innerWidth > 800) {
            closeMenu();
        }
    });
});
