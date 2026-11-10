document.addEventListener("DOMContentLoaded", function () {
    const editor = document.querySelector("#editor");

    if (editor) {
        const quill = new Quill("#editor", {
            theme: "snow",
            placeholder: "Write your reply here...",
            modules: {
                toolbar: [
                    ["bold", "italic", "underline"],
                    [{ list: "ordered" }, { list: "bullet" }],
                    ["link", "image"],
                    ["clean"]
                ]
            }
        });
    }
});

const accessibilityOpen = document.getElementById("accessibility-open");
const accessibilityMenu = document.getElementById("accessibility-menu");
const accessibilityClose = document.querySelector(".close-icon");

accessibilityOpen.addEventListener("click", () => {
    accessibilityMenu.hidden = false;
});

accessibilityClose.addEventListener("click", () => {
    accessibilityMenu.hidden = true;
});

// Text size
document.querySelectorAll("[data-text-size]").forEach(button => {
    button.addEventListener("click", () => {

        const size = button.dataset.textSize;

        document.body.classList.remove(
            "text-small",
            "text-normal",
            "text-large"
        );

        document.body.classList.add(`text-${size}`);

        // Save it
        localStorage.setItem("textSize", size);

        document
            .querySelectorAll("[data-text-size]")
            .forEach(btn => btn.classList.remove("active"));

        button.classList.add("active");
    });
});

// Text Spacing
document.querySelectorAll("[data-spacing]").forEach(button => {
    button.addEventListener("click", () => {

        const spacing = button.dataset.spacing;

        document.body.classList.remove(
            "spacing-normal",
            "spacing-increased",
            "spacing-extra"
        );

        document.body.classList.add(`spacing-${spacing}`);

        // Save it
        localStorage.setItem("textSpacing", spacing);

        document
            .querySelectorAll("[data-spacing]")
            .forEach(btn => btn.classList.remove("active"));

        button.classList.add("active");
    });
});


// Contrast
const contrastButton = document.querySelector("[data-contrast]");

contrastButton.addEventListener("click", () => {

    const enabled =
        document.body.classList.toggle("high-contrast");

    // Save true/false
    localStorage.setItem("highContrast", enabled);

    contrastButton.classList.toggle("active", enabled);
    contrastButton.textContent = enabled ? "Disable" : "Enable";
});

document.addEventListener("DOMContentLoaded", () => {

    // Text size
    const savedSize = localStorage.getItem("textSize");

    if (savedSize) {
        document.body.classList.add(`text-${savedSize}`);

        document
            .querySelectorAll("[data-text-size]")
            .forEach(button => {
                button.classList.toggle(
                    "active",
                    button.dataset.textSize === savedSize
                );
            });
    }


    // Text spacing
    const savedSpacing = localStorage.getItem("textSpacing");

    if (savedSpacing) {
        document.body.classList.add(`spacing-${savedSpacing}`);

        document
            .querySelectorAll("[data-spacing]")
            .forEach(button => {
                button.classList.toggle(
                    "active",
                    button.dataset.spacing === savedSpacing
                );
            });
    }


    // Contrast
    const savedContrast =
        localStorage.getItem("highContrast") === "true";

    if (savedContrast) {
        document.body.classList.add("high-contrast");

        const contrastButton =
            document.querySelector("[data-contrast]");

        if (contrastButton) {
            contrastButton.classList.add("active");
            contrastButton.textContent = "Disable";
        }
    }

});