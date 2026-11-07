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