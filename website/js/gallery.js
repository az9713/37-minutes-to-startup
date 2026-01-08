/**
 * Ultimate Life Organization Bundle - Gallery & Lightbox
 */

document.addEventListener('DOMContentLoaded', function() {
    initGallery();
    initLightbox();
    initFilters();
});

/**
 * Initialize Gallery
 */
function initGallery() {
    const galleryItems = document.querySelectorAll('.gallery-item');

    galleryItems.forEach(item => {
        item.addEventListener('click', function() {
            const img = this.querySelector('img');
            const title = this.querySelector('h5').textContent;
            openLightbox(img.src, title);
        });
    });
}

/**
 * Initialize Lightbox
 */
function initLightbox() {
    const lightbox = document.getElementById('lightbox');

    if (!lightbox) return;

    // Close on background click
    lightbox.addEventListener('click', function(e) {
        if (e.target === lightbox) {
            closeLightbox();
        }
    });

    // Close on escape key
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape' && lightbox.classList.contains('active')) {
            closeLightbox();
        }
    });
}

/**
 * Open Lightbox
 */
function openLightbox(src, title) {
    const lightbox = document.getElementById('lightbox');
    const lightboxImage = document.getElementById('lightbox-image');

    if (!lightbox || !lightboxImage) return;

    lightboxImage.src = src;
    lightboxImage.alt = title;
    lightbox.classList.add('active');

    // Prevent body scroll
    document.body.style.overflow = 'hidden';

    // Track event
    if (window.LifeOrgBundle) {
        window.LifeOrgBundle.trackEvent('Gallery', 'Open Lightbox', title);
    }
}

/**
 * Close Lightbox
 */
function closeLightbox() {
    const lightbox = document.getElementById('lightbox');

    if (!lightbox) return;

    lightbox.classList.remove('active');

    // Restore body scroll
    document.body.style.overflow = '';
}

/**
 * Initialize Category Filters
 */
function initFilters() {
    const filterButtons = document.querySelectorAll('.filter-btn');
    const galleryItems = document.querySelectorAll('.gallery-item');
    const noResults = document.getElementById('no-results');

    filterButtons.forEach(button => {
        button.addEventListener('click', function() {
            // Update active button
            filterButtons.forEach(btn => btn.classList.remove('active'));
            this.classList.add('active');

            const filter = this.dataset.filter;
            let visibleCount = 0;

            galleryItems.forEach(item => {
                const categories = item.dataset.category || '';

                if (filter === 'all' || categories.includes(filter)) {
                    item.style.display = 'block';
                    visibleCount++;

                    // Add animation
                    item.style.animation = 'fadeInUp 0.4s ease forwards';
                } else {
                    item.style.display = 'none';
                }
            });

            // Show/hide no results message
            if (noResults) {
                noResults.style.display = visibleCount === 0 ? 'block' : 'none';
            }

            // Track filter
            if (window.LifeOrgBundle) {
                window.LifeOrgBundle.trackEvent('Gallery', 'Filter', filter);
            }
        });
    });
}

/**
 * Gallery Grid Layout Toggle (optional)
 */
function setGalleryLayout(layout) {
    const gallery = document.getElementById('template-gallery');

    if (!gallery) return;

    if (layout === 'list') {
        gallery.style.gridTemplateColumns = '1fr';
    } else if (layout === 'compact') {
        gallery.style.gridTemplateColumns = 'repeat(auto-fill, minmax(200px, 1fr))';
    } else {
        // Default grid
        gallery.style.gridTemplateColumns = 'repeat(auto-fill, minmax(280px, 1fr))';
    }

    // Save preference
    if (window.LifeOrgBundle) {
        window.LifeOrgBundle.Storage.set('galleryLayout', layout);
    }
}

/**
 * Sort Gallery Items
 */
function sortGallery(sortBy) {
    const gallery = document.getElementById('template-gallery');
    const items = Array.from(gallery.querySelectorAll('.gallery-item'));

    items.sort((a, b) => {
        if (sortBy === 'name') {
            const nameA = a.querySelector('h5').textContent.toLowerCase();
            const nameB = b.querySelector('h5').textContent.toLowerCase();
            return nameA.localeCompare(nameB);
        } else if (sortBy === 'count') {
            const countA = parseInt(a.querySelector('.badge').textContent) || 0;
            const countB = parseInt(b.querySelector('.badge').textContent) || 0;
            return countB - countA;
        }
        return 0;
    });

    // Re-append in sorted order
    items.forEach(item => gallery.appendChild(item));
}

// Make functions globally available
window.openLightbox = openLightbox;
window.closeLightbox = closeLightbox;
window.setGalleryLayout = setGalleryLayout;
window.sortGallery = sortGallery;
