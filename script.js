
// Welcome message in the browser console
console.log("Welcome to Planify! ✨");

// Confirm before deleting a task
document.querySelectorAll(".delete").forEach(link => {
    link.addEventListener("click", function(event) {
        if (!confirm("Are you sure you want to delete this task?")) {
            event.preventDefault();
        }
    });
});
