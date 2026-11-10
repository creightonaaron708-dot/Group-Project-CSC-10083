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