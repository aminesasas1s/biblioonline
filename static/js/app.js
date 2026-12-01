(() => {
    const navToggle = document.querySelector("[data-nav-toggle]");
    const navLinks = document.querySelector("[data-nav-links]");

    if (navToggle && navLinks) {
        navToggle.addEventListener("click", () => {
            const isOpen = navToggle.getAttribute("aria-expanded") === "true";
            navToggle.setAttribute("aria-expanded", String(!isOpen));
            navLinks.classList.toggle("is-open", !isOpen);
        });
    }

    const searchInput = document.querySelector("[data-live-search]");
    const bookCards = Array.from(document.querySelectorAll("[data-book-card]"));
    const searchStatus = document.querySelector("[data-search-status]");
    const searchEmpty = document.querySelector(".search-empty");

    if (searchInput && bookCards.length) {
        const filterBooks = () => {
            const query = searchInput.value.trim().toLocaleLowerCase();
            let visibleCount = 0;

            bookCards.forEach((card) => {
                const matches = card.dataset.search.toLocaleLowerCase().includes(query);
                card.hidden = !matches;
                if (matches) visibleCount += 1;
            });

            if (searchEmpty) searchEmpty.hidden = visibleCount > 0;
            if (searchStatus) {
                searchStatus.textContent = query
                    ? `${visibleCount} matching title${visibleCount === 1 ? "" : "s"}`
                    : "";
            }
        };

        searchInput.addEventListener("input", filterBooks);
    }
})();
