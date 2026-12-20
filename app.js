const grid = document.querySelector("#card-grid");
const searchInput = document.querySelector("#neighborhood-search");
const filters = document.querySelector("#filters");
const resultCount = document.querySelector("#result-count");

let neighborhoods = [];
let activeFilter = "All";

const filterLabels = [
  "All",
  "North Side",
  "Central",
  "West Side",
  "South Side",
  "Far Southeast",
];

function escapeHtml(value) {
  const element = document.createElement("div");
  element.textContent = value;
  return element.innerHTML;
}

function renderFilters() {
  filters.innerHTML = filterLabels
    .map(
      (label) =>
        `<button class="filter${label === activeFilter ? " active" : ""}" type="button" data-filter="${label}">
          ${label}
        </button>`,
    )
    .join("");
}

function renderCards() {
  const search = searchInput.value.trim().toLowerCase();
  const visible = neighborhoods.filter((neighborhood) => {
    const matchesFilter =
      activeFilter === "All" || neighborhood.region === activeFilter;
    const matchesSearch =
      !search ||
      neighborhood.name.toLowerCase().includes(search) ||
      neighborhood.description.toLowerCase().includes(search);
    return matchesFilter && matchesSearch;
  });

  resultCount.textContent = `${visible.length} of ${neighborhoods.length} neighborhoods`;
  grid.innerHTML = visible
    .map((neighborhood) => {
      const credit = neighborhood.credit
        ? `<a href="${escapeHtml(neighborhood.source)}" target="_blank" rel="noreferrer">${escapeHtml(neighborhood.credit)}</a>`
        : "Chicago community area";
      return `
        <article class="card">
          <img
            class="card-image"
            src="${escapeHtml(neighborhood.image)}"
            alt="${escapeHtml(neighborhood.name)}, Chicago"
            loading="lazy"
            onerror="this.onerror=null;this.src='images/neighborhoods/chicago-fallback.svg'"
          />
          <div class="card-body">
            <span class="card-kicker">Community area ${neighborhood.number}</span>
            <h3>${escapeHtml(neighborhood.name)}</h3>
            <p class="card-description">${escapeHtml(neighborhood.description)}</p>
            <div class="card-footer">
              <span class="card-tag">${escapeHtml(neighborhood.region)}</span>
              <span class="photo-credit">${credit}</span>
            </div>
          </div>
        </article>
      `;
    })
    .join("");
}

filters.addEventListener("click", (event) => {
  const button = event.target.closest("[data-filter]");
  if (!button) return;
  activeFilter = button.dataset.filter;
  renderFilters();
  renderCards();
});

searchInput.addEventListener("input", renderCards);

fetch("data/neighborhoods.json")
  .then((response) => {
    if (!response.ok) throw new Error("Could not load neighborhood guide.");
    return response.json();
  })
  .then((data) => {
    neighborhoods = data;
    renderFilters();
    renderCards();
  })
  .catch(() => {
    resultCount.textContent = "Unable to load neighborhood data.";
  });
