/**
 * Ultimate Life Organization Bundle - Checkout & Payment Integration
 *
 * This file handles the Gumroad payment integration.
 * To set up:
 * 1. Create a Gumroad account at gumroad.com
 * 2. Create your product and get the product ID
 * 3. Update the GUMROAD_PRODUCT_ID below
 */

// ============================================
// CONFIGURATION - UPDATE THIS AFTER SETUP
// ============================================
const GUMROAD_PRODUCT_ID = 'YOUR_GUMROAD_PRODUCT_ID'; // Replace with your actual product ID
const PRODUCT_PRICE = 39;
const PRODUCT_NAME = 'Ultimate Life Organization Bundle';

// ============================================
// GUMROAD INTEGRATION
// ============================================

document.addEventListener('DOMContentLoaded', function() {
    initCheckout();
    loadGumroadScript();
    // Small delay to ensure main.js has initialized LifeOrgBundle
    setTimeout(function() {
        injectAdminDownload();
    }, 100);
});

/**
 * Load Gumroad Script
 */
function loadGumroadScript() {
    // Check if already loaded
    if (document.getElementById('gumroad-script')) return;

    const script = document.createElement('script');
    script.id = 'gumroad-script';
    script.src = 'https://gumroad.com/js/gumroad.js';
    script.async = true;
    document.head.appendChild(script);
}

/**
 * Initialize Checkout Buttons
 */
function initCheckout() {
    const buyButtons = document.querySelectorAll('.gumroad-button, #buy-button, [data-gumroad]');

    buyButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            e.preventDefault();
            openCheckout();
        });
    });
}

/**
 * Inject Admin Download Button (if unlocked)
 */
function injectAdminDownload() {
    // Check if admin access is unlocked
    if (!window.LifeOrgBundle || !window.LifeOrgBundle.isUnlocked()) {
        return;
    }

    // Create admin download button (dynamically - not in HTML source)
    function createDownloadBtn() {
        const dl = document.createElement('a');
        dl.href = 'products.zip';
        dl.download = 'Ultimate-Life-Organization-Bundle.zip';
        dl.className = 'btn btn-lg';
        dl.style.cssText = 'margin-top: 15px; background: linear-gradient(135deg, #10b981, #059669); color: white; width: 100%; display: block; text-align: center; padding: 15px 30px; border-radius: 8px; text-decoration: none; font-weight: 600;';
        dl.textContent = 'Download All (Admin)';
        return dl;
    }

    // Add to pricing card
    const pricingCard = document.querySelector('.pricing-card');
    if (pricingCard) {
        const buyBtn = pricingCard.querySelector('#buy-button');
        if (buyBtn) {
            const dl = createDownloadBtn();
            buyBtn.parentNode.insertBefore(dl, buyBtn.nextSibling);
        }
    }

    // Add to hero section buttons (find the container with the buttons)
    const heroSection = document.querySelector('.hero');
    if (heroSection) {
        const heroBtns = heroSection.querySelectorAll('.btn');
        if (heroBtns.length > 0) {
            const lastBtn = heroBtns[heroBtns.length - 1];
            const dl = createDownloadBtn();
            dl.style.cssText = 'margin-left: 15px; background: linear-gradient(135deg, #10b981, #059669); color: white; padding: 15px 30px; border-radius: 8px; text-decoration: none; font-weight: 600; display: inline-block;';
            lastBtn.parentNode.appendChild(dl);
        }
    }
}

/**
 * Open Gumroad Checkout
 */
function openCheckout() {
    // If Gumroad product ID is not set, show instructions
    if (GUMROAD_PRODUCT_ID === 'YOUR_GUMROAD_PRODUCT_ID') {
        showSetupInstructions();
        return;
    }

    // Track checkout initiation
    if (window.LifeOrgBundle) {
        window.LifeOrgBundle.trackEvent('Checkout', 'Initiate', PRODUCT_NAME);
    }

    // Open Gumroad overlay
    if (window.GumroadOverlay) {
        window.GumroadOverlay.show({ productId: GUMROAD_PRODUCT_ID });
    } else {
        // Fallback to direct link
        window.open(`https://gumroad.com/l/${GUMROAD_PRODUCT_ID}`, '_blank');
    }
}

/**
 * Show Setup Instructions (for demo purposes)
 */
function showSetupInstructions() {
    const modal = document.createElement('div');
    modal.className = 'checkout-modal';
    modal.innerHTML = `
        <div class="checkout-modal-content">
            <button class="checkout-modal-close" onclick="this.parentElement.parentElement.remove()">&times;</button>
            <h3>Payment Setup Required</h3>
            <p>To enable purchases, you need to:</p>
            <ol style="text-align: left; padding-left: 20px; margin: 20px 0;">
                <li>Create a free account at <a href="https://gumroad.com" target="_blank">gumroad.com</a></li>
                <li>Create a new product and upload the template ZIP file</li>
                <li>Set the price to $39</li>
                <li>Copy your product ID from the product URL</li>
                <li>Update the <code>config.json</code> file with your product ID</li>
                <li>Re-run the deploy script</li>
            </ol>
            <p style="color: var(--gray-500); font-size: 0.9rem;">
                This is a demo site. Once you complete the Gumroad setup, customers will be able to purchase directly.
            </p>
            <button class="btn btn-primary" onclick="this.parentElement.parentElement.remove()">Got it!</button>
        </div>
    `;

    modal.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: rgba(0,0,0,0.8);
        display: flex;
        align-items: center;
        justify-content: center;
        z-index: 10000;
        padding: 20px;
    `;

    const content = modal.querySelector('.checkout-modal-content');
    content.style.cssText = `
        background: white;
        padding: 40px;
        border-radius: 12px;
        max-width: 500px;
        width: 100%;
        position: relative;
        text-align: center;
    `;

    const closeBtn = modal.querySelector('.checkout-modal-close');
    closeBtn.style.cssText = `
        position: absolute;
        top: 15px;
        right: 15px;
        background: none;
        border: none;
        font-size: 24px;
        cursor: pointer;
        color: var(--gray-500);
    `;

    document.body.appendChild(modal);

    // Close on background click
    modal.addEventListener('click', function(e) {
        if (e.target === modal) {
            modal.remove();
        }
    });
}

/**
 * Handle Purchase Success (webhook callback)
 */
function onPurchaseSuccess(data) {
    // Track conversion
    if (window.LifeOrgBundle) {
        window.LifeOrgBundle.trackEvent('Checkout', 'Success', PRODUCT_NAME);
    }

    // Show thank you message
    if (window.LifeOrgBundle) {
        window.LifeOrgBundle.showToast('Thank you for your purchase! Check your email for the download link.', 'success');
    }

    // Optionally redirect to thank you page
    // window.location.href = 'thank-you.html';
}

/**
 * Handle Purchase Error
 */
function onPurchaseError(error) {
    // Track error
    if (window.LifeOrgBundle) {
        window.LifeOrgBundle.trackEvent('Checkout', 'Error', error.message || 'Unknown error');
    }

    // Show error message
    if (window.LifeOrgBundle) {
        window.LifeOrgBundle.showToast('There was an error processing your payment. Please try again.', 'error');
    }
}

/**
 * Apply Discount Code (if implementing custom checkout)
 */
function applyDiscount(code) {
    const discounts = {
        'LAUNCH20': 0.20,
        'WELCOME10': 0.10,
        'FRIEND15': 0.15
    };

    const discount = discounts[code.toUpperCase()];

    if (discount) {
        const newPrice = PRODUCT_PRICE * (1 - discount);
        return {
            valid: true,
            discount: discount * 100,
            newPrice: newPrice.toFixed(2)
        };
    }

    return {
        valid: false,
        message: 'Invalid discount code'
    };
}

/**
 * Format Price
 */
function formatPrice(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(amount);
}

// Make functions globally available
window.openCheckout = openCheckout;
window.applyDiscount = applyDiscount;
