/**
 * Ultimate Life Organization Bundle - Search Functionality
 */

document.addEventListener('DOMContentLoaded', function() {
    initSearch();
});

/**
 * Initialize Search
 */
function initSearch() {
    const searchInput = document.getElementById('search-input');

    if (!searchInput) return;

    // Search on input
    searchInput.addEventListener('input', debounce(function() {
        searchTemplates();
    }, 300));

    // Search on enter
    searchInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            searchTemplates();
        }
    });
}

/**
 * Perform Search
 */
function searchTemplates() {
    const searchInput = document.getElementById('search-input');
    const query = searchInput.value.toLowerCase().trim();
    const galleryItems = document.querySelectorAll('.gallery-item');
    const noResults = document.getElementById('no-results');
    const filterButtons = document.querySelectorAll('.filter-btn');

    // Reset filter buttons
    filterButtons.forEach(btn => {
        btn.classList.remove('active');
        if (btn.dataset.filter === 'all') {
            btn.classList.add('active');
        }
    });

    let visibleCount = 0;

    galleryItems.forEach(item => {
        const title = item.querySelector('h5').textContent.toLowerCase();
        const description = item.querySelector('p').textContent.toLowerCase();
        const keywords = (item.dataset.keywords || '').toLowerCase();
        const category = (item.dataset.category || '').toLowerCase();

        const searchText = `${title} ${description} ${keywords} ${category}`;

        if (query === '' || searchText.includes(query)) {
            item.style.display = 'block';
            visibleCount++;

            // Highlight match (optional)
            if (query) {
                item.style.animation = 'fadeInUp 0.3s ease forwards';
            }
        } else {
            item.style.display = 'none';
        }
    });

    // Show/hide no results message
    if (noResults) {
        noResults.style.display = visibleCount === 0 ? 'block' : 'none';
    }

    // Track search
    if (query && window.LifeOrgBundle) {
        window.LifeOrgBundle.trackEvent('Search', 'Query', query);
    }
}

/**
 * Clear Search
 */
function clearSearch() {
    const searchInput = document.getElementById('search-input');

    if (searchInput) {
        searchInput.value = '';
        searchTemplates();
    }

    // Reset filter to "All"
    const filterButtons = document.querySelectorAll('.filter-btn');
    filterButtons.forEach(btn => {
        btn.classList.remove('active');
        if (btn.dataset.filter === 'all') {
            btn.classList.add('active');
        }
    });
}

/**
 * Debounce Helper
 */
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

/**
 * Highlight Search Term (optional enhancement)
 */
function highlightText(element, term) {
    const text = element.textContent;
    const regex = new RegExp(`(${term})`, 'gi');
    const highlighted = text.replace(regex, '<mark>$1</mark>');
    element.innerHTML = highlighted;
}

/**
 * Remove Highlights
 */
function removeHighlights(element) {
    element.innerHTML = element.textContent;
}

/**
 * Search Suggestions (optional enhancement)
 */
const searchSuggestions = [
    'daily planner',
    'weekly planner',
    'budget tracker',
    'meal planner',
    'habit tracker',
    'fitness',
    'goals',
    'cleaning',
    'student',
    'family'
];

function showSearchSuggestions(query) {
    // This could show a dropdown of suggestions
    const matches = searchSuggestions.filter(s =>
        s.toLowerCase().includes(query.toLowerCase())
    );
    return matches.slice(0, 5);
}

// Make functions globally available
window.searchTemplates = searchTemplates;
window.clearSearch = clearSearch;
