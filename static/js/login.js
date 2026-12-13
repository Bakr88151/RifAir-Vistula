
document.addEventListener("DOMContentLoaded", () => {
    // Get login and registration elements
    const loginTab = document.getElementById("login-tab");
    const registerTab = document.getElementById("register-tab");

    const loginForm = document.getElementById("login-panel");
    const registerForm = document.getElementById("register-panel");

    const authTitle = document.getElementById("auth-title");
    const authDescription = document.getElementById("auth-description");

    // Registration password fields
    const registerPassword = document.getElementById("register-password");
    const confirmPassword = document.getElementById("confirm-password");

    // Stop if essential elements are missing
    if (
        !loginTab ||
        !registerTab ||
        !loginForm ||
        !registerForm
    ) {
        console.error("Authentication form elements could not be found.");
        return;
    }

    // ----------------------------------------
    // Switch between login and registration
    // ----------------------------------------

    function showForm(mode) {
        const isLogin = mode === "login";

        // Show the selected form
        loginForm.hidden = !isLogin;
        registerForm.hidden = isLogin;

        loginForm.classList.toggle("hidden", !isLogin);
        registerForm.classList.toggle("hidden", isLogin);

        // Update tab styling
        loginTab.classList.toggle("active", isLogin);
        registerTab.classList.toggle("active", !isLogin);

        // Update accessibility attributes
        loginTab.setAttribute("aria-selected", String(isLogin));
        registerTab.setAttribute("aria-selected", String(!isLogin));

        // Update page heading
        if (authTitle) {
            authTitle.textContent = isLogin
                ? "Welcome back"
                : "Create account";
        }

        if (authDescription) {
            authDescription.textContent = isLogin
                ? "Enter your details to access your account."
                : "Join RifAir and start planning your journeys.";
        }
    }

    // Main authentication tabs
    loginTab.addEventListener("click", () => {
        showForm("login");
    });

    registerTab.addEventListener("click", () => {
        showForm("register");
    });

    // Inline links inside the forms
    document.querySelectorAll("[data-switch]").forEach(button => {
        button.addEventListener("click", () => {
            showForm(button.dataset.switch);
        });
    });

    // ----------------------------------------
    // Registration password validation
    // ----------------------------------------

    function validatePasswords() {
        if (!registerPassword || !confirmPassword) {
            return;
        }

        if (
            confirmPassword.value &&
            registerPassword.value !== confirmPassword.value
        ) {
            confirmPassword.setCustomValidity(
                "The passwords do not match."
            );
        } else {
            confirmPassword.setCustomValidity("");
        }
    }

    if (registerPassword && confirmPassword) {
        // Validate whenever either password changes
        registerPassword.addEventListener("input", validatePasswords);
        confirmPassword.addEventListener("input", validatePasswords);

        // Only perform the additional password-match check here.
        // The browser automatically handles required, email and minlength.
        registerForm.addEventListener("submit", event => {
            validatePasswords();

            if (registerPassword.value !== confirmPassword.value) {
                event.preventDefault();

                confirmPassword.reportValidity();
                confirmPassword.focus();

                return;
            }

            // The passwords match.
            // Allow the browser to submit the POST request to Flask.
            console.log("Registration form valid. Submitting to Flask...");
        });
    }

    // ----------------------------------------
    // Initial form selection
    // ----------------------------------------

    // Respect the form initially displayed by the HTML.
    showForm(registerForm.hidden ? "login" : "register");
});
