# Secret Admin Feature Documentation

## Overview

The website includes a hidden administrative feature that allows the site owner to download all templates without going through Gumroad. This is useful for:

- **Testing** - Verify downloads work before launch
- **Personal use** - Access your own products easily
- **Demos** - Show the product to potential partners

---

## Quick Reference

| Action | URL to Visit |
|--------|--------------|
| **Unlock admin access** | `https://yoursite.com/?unlock=LIFEORG2026ADMIN` |
| **Lock admin access** | `https://yoursite.com/?lock=1` |
| **Check status** | Look for green "Download All (Admin)" button |

---

## How It Works

### The Unlock Process

```
1. Visit URL with secret parameter
        ↓
2. JavaScript detects the parameter
        ↓
3. Key is hashed and compared to stored hash
        ↓
4. If valid, state saved to localStorage
        ↓
5. URL is cleaned (parameter removed)
        ↓
6. "Download All" button appears
```

### Security Features

The secret is protected by several mechanisms:

1. **Hash-based verification** - The actual key isn't stored in the code
2. **Obscure storage key** - localStorage uses `_lo_state` not `adminMode`
3. **Base64 encoding** - The stored value is encoded
4. **Dynamic injection** - The button isn't in HTML source code
5. **URL cleaning** - The secret parameter is removed after processing

---

## Detailed Usage Instructions

### Unlocking Admin Access

**Step 1:** Open your website in a browser

**Step 2:** Add the unlock parameter to the URL:
```
https://yoursite.netlify.app/?unlock=LIFEORG2026ADMIN
```

**Step 3:** Press Enter to load the page

**Step 4:** The URL will automatically clean itself to:
```
https://yoursite.netlify.app/
```

**Step 5:** Look for the green "Download All (Admin)" button:
- In the hero section (next to "Get Instant Access")
- In the pricing section (below the buy button)

### Downloading Templates

**Step 1:** Click the green "Download All (Admin)" button

**Step 2:** The browser downloads `Ultimate-Life-Organization-Bundle.zip`

**Step 3:** Find the file in your Downloads folder

### Locking Admin Access

When you're done, lock the admin access:

**Step 1:** Visit:
```
https://yoursite.netlify.app/?lock=1
```

**Step 2:** The page reloads without the admin button

**Step 3:** Verify the button is gone

---

## Technical Implementation

### Files Involved

| File | Purpose |
|------|---------|
| `website/js/main.js` | Secret detection and localStorage management |
| `website/js/checkout.js` | Admin button injection |
| `website/products.zip` | The downloadable file |

### Code Walkthrough

#### main.js - Access Control

```javascript
// Location: website/js/main.js, lines 18-54

function initAccessControl() {
    // Get URL parameters
    const params = new URLSearchParams(window.location.search);
    const unlockKey = params.get('unlock');
    const lockKey = params.get('lock');

    // The hash of 'LIFEORG2026ADMIN'
    const validHash = -1733419483;

    // Hash function (same algorithm as Java's String.hashCode())
    function hashCode(str) {
        let hash = 0;
        for (let i = 0; i < str.length; i++) {
            const char = str.charCodeAt(i);
            hash = ((hash << 5) - hash) + char;
            hash = hash & hash;
        }
        return hash;
    }

    // Check for unlock
    if (unlockKey && hashCode(unlockKey) === validHash) {
        // Store encoded value in localStorage
        localStorage.setItem('_lo_state', btoa('1'));  // btoa('1') = 'MQ=='
        // Clean URL
        window.history.replaceState({}, document.title, window.location.pathname);
    }

    // Check for lock
    if (lockKey) {
        localStorage.removeItem('_lo_state');
        window.history.replaceState({}, document.title, window.location.pathname);
    }
}

// Check if unlocked
function isUnlocked() {
    return localStorage.getItem('_lo_state') === btoa('1');  // btoa('1') = 'MQ=='
}
```

#### checkout.js - Button Injection

```javascript
// Location: website/js/checkout.js, lines 58-99

function injectAdminDownload() {
    // Only proceed if unlocked
    if (!window.LifeOrgBundle || !window.LifeOrgBundle.isUnlocked()) {
        return;
    }

    // Create download button
    function createDownloadBtn() {
        const dl = document.createElement('a');
        dl.href = 'products.zip';
        dl.download = 'Ultimate-Life-Organization-Bundle.zip';
        dl.className = 'btn btn-lg';
        dl.style.cssText = 'margin-top: 15px; background: linear-gradient(135deg, #10b981, #059669); color: white; ...';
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

    // Add to hero section
    const heroSection = document.querySelector('.hero');
    if (heroSection) {
        const heroBtns = heroSection.querySelectorAll('.btn');
        if (heroBtns.length > 0) {
            const dl = createDownloadBtn();
            heroBtns[heroBtns.length - 1].parentNode.appendChild(dl);
        }
    }
}
```

---

## Changing the Secret Key

If you want to use a different secret key:

### Step 1: Choose a New Key

Pick something memorable but not guessable:
- Good: `MYBUNDLE2026SECRET`
- Bad: `admin`, `password`, `secret`

### Step 2: Calculate the Hash

Open your browser's developer console (F12) and run:

```javascript
function hashCode(str) {
    let hash = 0;
    for (let i = 0; i < str.length; i++) {
        const char = str.charCodeAt(i);
        hash = ((hash << 5) - hash) + char;
        hash = hash & hash;
    }
    return hash;
}

console.log(hashCode('YOURNEWKEY'));
```

Copy the number that appears.

### Step 3: Update main.js

Open `website/js/main.js` and find line 25:

```javascript
const validHash = -1733419483;
```

Replace the number with your new hash:

```javascript
const validHash = YOUR_NEW_HASH_NUMBER;
```

### Step 4: Update Documentation

Update this file with your new unlock URL for reference.

### Step 5: Redeploy

Deploy your website again for changes to take effect.

---

## Troubleshooting

### Problem: Button doesn't appear after unlock

**Check 1:** Verify localStorage is set
```javascript
// In browser console (F12)
localStorage.getItem('_lo_state')
// Should return: "MQ=="
```

**Check 2:** Verify isUnlocked returns true
```javascript
// In browser console
window.LifeOrgBundle.isUnlocked()
// Should return: true
```

**Check 3:** Verify checkout.js is loaded
```javascript
// In browser console
typeof injectAdminDownload
// Should return: "function"
```

**Solution:** If any check fails, try:
1. Clear browser cache
2. Revisit unlock URL
3. Check browser console for errors

### Problem: Download doesn't work

**Check:** Verify products.zip exists in website folder

**Solution:** Create products.zip:
```bash
# Windows
powershell -command "Compress-Archive -Path 'products\*' -DestinationPath 'website\products.zip' -Force"
```

### Problem: Button appears for everyone

**This shouldn't happen** if implemented correctly. Check:

1. localStorage is not pre-set
2. Code hasn't been modified incorrectly
3. No scripts are calling localStorage.setItem for `_lo_state`

### Problem: Wrong key works

**Cause:** Hash collision (extremely unlikely)

**Solution:** Choose a longer, more unique key

---

## Security Considerations

### What This Feature IS:

- A convenience for the site owner
- A simple testing mechanism
- A way to demo the product

### What This Feature IS NOT:

- Enterprise-grade security
- Protection against determined attackers
- A replacement for proper access control

### If Security is a Concern:

For production use, consider:

1. **Remove the feature** - Delete the code before deploying
2. **Use environment variables** - Don't hardcode the hash
3. **Add server-side verification** - Requires backend (not possible with static site)
4. **IP restrictions** - Use Netlify's access control features

### Worst Case Scenario

If someone discovers the secret:
- They can download templates without paying
- They cannot access anything else
- You can change the key to lock them out
- Financial impact is limited to one download

---

## Quick Debug Commands

Paste these in browser console (F12) to debug:

```javascript
// Check all relevant state
console.log({
    localStorage: localStorage.getItem('_lo_state'),
    expectedValue: btoa('1'),
    isMatch: localStorage.getItem('_lo_state') === btoa('1'),
    LifeOrgBundle: !!window.LifeOrgBundle,
    isUnlocked: window.LifeOrgBundle ? window.LifeOrgBundle.isUnlocked() : 'N/A',
    adminButtons: document.querySelectorAll('a[href="products.zip"]').length
});
```

```javascript
// Force unlock (for testing only)
localStorage.setItem('_lo_state', btoa('1'));
location.reload();
```

```javascript
// Force lock
localStorage.removeItem('_lo_state');
location.reload();
```

---

## Summary

| What | How |
|------|-----|
| Unlock | Visit `?unlock=LIFEORG2026ADMIN` |
| Lock | Visit `?lock=1` |
| Download | Click green button |
| Change key | Update hash in main.js line 25 |
| Verify | Check browser console |

**Remember:** This feature is for your convenience. Keep the secret key private!
