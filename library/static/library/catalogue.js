const results = document.getElementById("book-results");
const statusMsg = document.getElementById("status-msg");
const searchInput = document.getElementById("search-input");

function showError(err) {
  results.innerHTML = "";
  statusMsg.className = "alert alert-danger";
  statusMsg.textContent = err instanceof TypeError
    ? "Network problem: please check your connection and try again."
    : "Sorry, the catalogue could not be loaded. Please try again later.";
  console.error(err);
}

async function searchBooks(term) {
  statusMsg.textContent = "";
  statusMsg.className = "";
  const query = term.trim().toLowerCase();
  if (!query) { results.innerHTML = ""; return; }
  try {
    const response = await fetch("/api/books/");
    if (!response.ok) throw new Error(`Server responded with ${response.status}`);
    const books = await response.json();
    const matches = books.filter(b => b.title.toLowerCase().includes(query));
    results.innerHTML = "";
    if (matches.length === 0) { statusMsg.textContent = `No books match "${term}".`; return; }
    matches.forEach(b => {
      const li = document.createElement("li");
      li.textContent = `${b.title} (ID ${b.id}) – ${b.is_available ? "Available" : "Checked out"}`;
      results.appendChild(li);
    });
  } catch (err) { showError(err); }
}
searchInput.addEventListener("input", () => searchBooks(searchInput.value));

const form = document.getElementById("borrow-form");
const bookInput = document.getElementById("book-id");
const bookError = document.getElementById("book-id-error");
form.addEventListener("submit", (event) => {
  bookError.textContent = "";
  bookInput.removeAttribute("aria-invalid");
  if (bookInput.value.trim() === "") {
    event.preventDefault();
    bookError.textContent = "Please enter a book ID before submitting your request.";
    bookInput.setAttribute("aria-invalid", "true");
    bookInput.focus();
  }
});
