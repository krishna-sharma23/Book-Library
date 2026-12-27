const FORM = document.querySelector("form");
const SEARCH_FIELD = document.getElementById("search-field");
const BOOK_GRID = document.getElementById("book-grid")

history.replaceState(null, "", location.pathname);

FORM.addEventListener("submit", (event) => {
    event.preventDefault();

    const query = SEARCH_FIELD.value.trim();
    if (!query) return;

    fetch(`/search/?${new URLSearchParams({ q: query })}`)
        .then(response => {
            if (!response.ok) throw new Error(`HTTP ${response.status}`);
            return response.json();
        })
        .then(data => {
            console.log(data.results)
            renderBooks(data.results, query)
        })
        .catch(error => console.error(error));
});

function renderBooks(books, q) {
    const CONTAINER = document.getElementById("result");
    CONTAINER.replaceChildren()

    if (books.length === 0) {
        CONTAINER.textContent = "No Book Found.";
        return;
    }

    const TITLE = document.createElement("h1");
    TITLE.textContent = `Search Result From ${q}`;

    for (const book of books) {
        const card = document.createElement("div");

        if (book.cover) {
            const img = document.createElement("img");
            img.src = book.cover;
            img.alt = book.title;
            card.append(img);
        }

        const title = document.createElement("a");
        title.href = book.link;
        title.textContent = book.title;

        const authors = document.createElement("p");
        authors.textContent = book.authors.join(", ") || "Unknown author";

        card.append(title, authors);
        CONTAINER.append(card);
    }
    BOOK_GRID.style.display = "none";
}