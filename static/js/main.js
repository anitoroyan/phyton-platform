
document.addEventListener("DOMContentLoaded", function () {
    const menuButton = document.getElementById("mobileMenuToggle");
    const mobileNav = document.getElementById("mobileNav");

    if (menuButton && mobileNav) {
        menuButton.addEventListener("click", function () {
            mobileNav.classList.toggle("open");
        });
    }

    // Close mobile menu after selecting a link
    document.querySelectorAll(".mobile-nav a").forEach(function (link) {
        link.addEventListener("click", function () {
            if (mobileNav) {
                mobileNav.classList.remove("open");
            }
        });
    });

    // Automatically hide success messages after a short delay
    document.querySelectorAll(".message-success").forEach(function (message) {
        setTimeout(function () {
            message.style.opacity = "0";
            message.style.transition = "opacity .4s ease";
            setTimeout(function () {
                message.remove();
            }, 400);
        }, 5000);
    });

    // Add visual feedback to forms
    document.querySelectorAll("form").forEach(function (form) {
        form.addEventListener("submit", function () {
            const button = form.querySelector('button[type="submit"]');
            if (button && !button.disabled) {
                button.dataset.originalText = button.textContent;
                button.textContent = "Please wait...";
            }
        });
    });
});
