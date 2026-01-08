# Deployment Guide - Ultimate Life Organization Bundle

## Overview

This guide walks you through deploying your website to the internet, step by step. No prior experience with web hosting is required.

---

## Table of Contents

1. [Understanding Web Hosting](#1-understanding-web-hosting)
2. [Prerequisites Checklist](#2-prerequisites-checklist)
3. [Method 1: Netlify Drag & Drop (Easiest)](#3-method-1-netlify-drag--drop-easiest)
4. [Method 2: Netlify CLI (Advanced)](#4-method-2-netlify-cli-advanced)
5. [Setting Up Gumroad Payments](#5-setting-up-gumroad-payments)
6. [Connecting Gumroad to Your Site](#6-connecting-gumroad-to-your-site)
7. [Custom Domain Setup (Optional)](#7-custom-domain-setup-optional)
8. [Going Live Checklist](#8-going-live-checklist)
9. [Updating Your Site](#9-updating-your-site)
10. [Troubleshooting Deployment Issues](#10-troubleshooting-deployment-issues)

---

## 1. Understanding Web Hosting

### What is Web Hosting?

Web hosting is like renting space on the internet for your website. When someone types your website address, the hosting service delivers your files to their browser.

### Why Netlify?

We use **Netlify** because:
- **Free tier** - Host your site for $0/month
- **Easy setup** - No technical configuration needed
- **Fast** - Your site loads quickly worldwide
- **Secure** - Automatic HTTPS (the padlock in browser)
- **Reliable** - 99.99% uptime

### How It Works

```
Your Computer                    Internet                     Visitor
     │                              │                            │
     │   Upload website files       │                            │
     ├─────────────────────────────▶│                            │
     │                              │                            │
     │                         ┌────┴────┐                       │
     │                         │ NETLIFY │                       │
     │                         │ Hosting │                       │
     │                         └────┬────┘                       │
     │                              │                            │
     │                              │   Deliver website          │
     │                              ├───────────────────────────▶│
     │                              │                            │
```

---

## 2. Prerequisites Checklist

Before deploying, ensure you have:

- [ ] All website files in the `website` folder
- [ ] The `products.zip` file created (for admin downloads)
- [ ] A Gumroad account (we'll set this up)
- [ ] A modern web browser (Chrome, Firefox, Edge)

### Create products.zip

If you haven't already:

**Windows:**
1. Open Command Prompt
2. Navigate to startup folder:
   ```
   cd C:\Users\simon\Downloads\claude_code_mollick\startup
   ```
3. Run:
   ```
   powershell -command "Compress-Archive -Path 'products\*' -DestinationPath 'website\products.zip' -Force"
   ```

**Mac/Linux:**
```bash
cd /path/to/startup
cd products && zip -r ../website/products.zip . && cd ..
```

---

## 3. Method 1: Netlify Drag & Drop (Easiest)

This method requires no installation and takes about 2 minutes.

### Step 1: Open Netlify Drop

1. Open your web browser
2. Go to: **https://app.netlify.com/drop**
3. You'll see a page that says "Drag and drop your site output folder here"

### Step 2: Prepare Your Folder

1. Open File Explorer (Windows) or Finder (Mac)
2. Navigate to: `C:\Users\simon\Downloads\claude_code_mollick\startup`
3. Find the `website` folder

### Step 3: Drag and Drop

1. Drag the entire `website` folder
2. Drop it onto the Netlify page
3. Wait for upload (usually 10-30 seconds)

### Step 4: Get Your URL

After upload completes:
1. Netlify shows your new site URL
2. It looks like: `random-name-12345.netlify.app`
3. Click the URL to see your live site!

### Step 5: Save Your URL

**Important:** Write down or bookmark your URL. You'll need it later.

**Screenshot of the process:**
```
┌─────────────────────────────────────────────────────────────┐
│  NETLIFY                                                     │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │                                                        │   │
│  │     Drag and drop your site output folder here        │   │
│  │                                                        │   │
│  │              📁 ← Drop 'website' folder here          │   │
│  │                                                        │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 4. Method 2: Netlify CLI (Advanced)

This method is better for frequent updates.

### Step 1: Install Node.js

1. Go to: **https://nodejs.org/**
2. Download the "LTS" version
3. Run the installer
4. Click "Next" through all prompts
5. Restart your command prompt

### Step 2: Verify Installation

Open Command Prompt and type:
```
node --version
```
You should see something like: `v18.17.0`

### Step 3: Install Netlify CLI

```
npm install -g netlify-cli
```

Wait for installation to complete (1-2 minutes).

### Step 4: Login to Netlify

```
netlify login
```

1. This opens your browser
2. Click "Authorize"
3. Return to command prompt

### Step 5: Deploy Your Site

```
cd C:\Users\simon\Downloads\claude_code_mollick\startup\website
netlify deploy --prod --dir=.
```

**First time deploying?**
- Choose "Create & configure a new site"
- Pick a team (usually your name)
- Choose a site name or leave blank for random

### Step 6: Verify Deployment

The CLI shows your live URL. Open it in your browser to verify.

---

## 5. Setting Up Gumroad Payments

Gumroad handles all payment processing. Here's how to set it up.

### Step 1: Create Gumroad Account

1. Go to: **https://gumroad.com/**
2. Click "Start selling"
3. Enter your email
4. Create a password
5. Verify your email

### Step 2: Set Up Payment Info

1. Click your profile icon (top right)
2. Go to "Settings"
3. Click "Payments"
4. Add your bank account or PayPal
5. This is where your money goes!

### Step 3: Create Your Product

1. Click "Products" in the menu
2. Click "New Product"
3. Select "Digital Product"

### Step 4: Fill In Product Details

**Name:**
```
Ultimate Life Organization Bundle
```

**Description:**
```
545+ professionally designed printable templates to organize every aspect of your life. Includes daily planners, budget trackers, habit trackers, meal planners, and more!

What's included:
- 545+ PDF templates
- 20 complete categories
- Print unlimited copies
- Free lifetime updates
```

**Price:**
```
$39
```

### Step 5: Upload Your Product

1. Click "Content" tab
2. Click "Upload file"
3. Navigate to your `startup` folder
4. Select `products.zip` (or create it from the `products` folder)
5. Wait for upload

### Step 6: Configure Settings

1. Click "Settings" tab
2. **Cover image:** Upload a preview image
3. **Call to action:** "I want this!"
4. **Refund policy:** 30 days
5. **Require email:** Yes

### Step 7: Publish

1. Review all information
2. Click "Publish" button
3. Your product is now live!

### Step 8: Get Your Product ID

1. Look at the URL bar
2. Find the part after `/l/`
3. Example: `gumroad.com/l/abc123` → ID is `abc123`
4. **Write this down - you need it next!**

---

## 6. Connecting Gumroad to Your Site

Now connect your Gumroad product to your website.

### Step 1: Open checkout.js

1. Navigate to: `startup/website/js/`
2. Open `checkout.js` in a text editor

### Step 2: Find the Product ID Line

Look for line 14:
```javascript
const GUMROAD_PRODUCT_ID = 'YOUR_GUMROAD_PRODUCT_ID';
```

### Step 3: Replace with Your ID

Change it to your actual product ID:
```javascript
const GUMROAD_PRODUCT_ID = 'abc123';  // Your actual ID here
```

### Step 4: Save the File

Press `Ctrl+S` (Windows) or `Cmd+S` (Mac)

### Step 5: Re-deploy Your Site

**Drag & Drop method:**
1. Go to Netlify
2. Find your site
3. Go to "Deploys"
4. Drag the `website` folder again

**CLI method:**
```
cd C:\Users\simon\Downloads\claude_code_mollick\startup\website
netlify deploy --prod --dir=.
```

### Step 6: Test the Integration

1. Go to your live site
2. Click "Get Instant Access - $39"
3. The Gumroad checkout should appear
4. **Don't complete the purchase** - just verify it works

---

## 7. Custom Domain Setup (Optional)

Want `yourname.com` instead of `random.netlify.app`?

### Step 1: Buy a Domain

Popular domain registrars:
- **Namecheap** - https://namecheap.com (~$10/year)
- **Google Domains** - https://domains.google (~$12/year)
- **GoDaddy** - https://godaddy.com (~$15/year)

### Step 2: Add Domain in Netlify

1. Go to Netlify dashboard
2. Click your site
3. Go to "Domain settings"
4. Click "Add custom domain"
5. Enter your domain (e.g., `lifeorgbundle.com`)

### Step 3: Configure DNS

Netlify shows instructions for your registrar:

**Option A: Netlify DNS (Recommended)**
1. Copy the nameservers Netlify provides
2. Go to your domain registrar
3. Find "DNS" or "Nameservers" settings
4. Replace existing nameservers with Netlify's

**Option B: External DNS**
1. Add CNAME record pointing to your Netlify site
2. Example: `www` → `yoursite.netlify.app`

### Step 4: Wait for Propagation

- DNS changes take 1-48 hours to spread globally
- Usually works within 1-2 hours
- Netlify shows status on the domain settings page

### Step 5: HTTPS Certificate

Netlify automatically creates a free HTTPS certificate:
1. Go to "Domain settings"
2. Scroll to "HTTPS"
3. Click "Verify DNS configuration"
4. Click "Provision certificate"
5. Wait a few minutes

---

## 8. Going Live Checklist

Before announcing your site to the world, verify everything works:

### Website Functionality
- [ ] Homepage loads correctly
- [ ] All navigation links work
- [ ] Images display properly
- [ ] Mobile view looks good (test on your phone)
- [ ] FAQ accordion works

### Payment Integration
- [ ] "Get Instant Access" button opens Gumroad
- [ ] Price shows correctly ($39)
- [ ] Product description is accurate

### Product Delivery
- [ ] Test purchase (use Gumroad's test mode)
- [ ] Download link works
- [ ] ZIP file contains all templates
- [ ] PDFs open correctly

### Contact & Legal
- [ ] Contact form works (or shows success message)
- [ ] Email address is correct
- [ ] Privacy policy/terms exist (if required in your region)

### Admin Access (For You)
- [ ] Secret unlock works: `?unlock=LIFEORG2026ADMIN`
- [ ] Download button appears
- [ ] Admin download works
- [ ] Lock works: `?lock=1`

---

## 9. Updating Your Site

### When to Update

Update your site when you:
- Fix a typo or error
- Add new features
- Change prices
- Add new templates

### How to Update

**Method 1: Drag & Drop**
1. Make changes to files in `website` folder
2. Go to Netlify → Your site → Deploys
3. Drag the `website` folder to deploy area
4. Wait for deployment (30 seconds)

**Method 2: CLI**
```bash
cd C:\Users\simon\Downloads\claude_code_mollick\startup\website
netlify deploy --prod --dir=.
```

### Viewing Deployment History

1. Go to Netlify dashboard
2. Click your site
3. Click "Deploys"
4. See all previous deployments
5. Click any deploy to see details
6. Can "Rollback" to previous version if needed

---

## 10. Troubleshooting Deployment Issues

### Problem: Site shows "Page not found"

**Cause:** Missing `index.html` in root folder

**Solution:**
1. Verify `index.html` exists in `website` folder
2. Re-deploy

### Problem: Images not loading

**Cause:** Incorrect file paths

**Solution:**
1. Check image paths in HTML
2. Paths should be relative: `images/photo.jpg` not `/images/photo.jpg`
3. Verify images exist in `website/images` folder

### Problem: Gumroad popup not appearing

**Cause:** Gumroad script not loading or wrong product ID

**Solution:**
1. Check browser console for errors (Press F12)
2. Verify `GUMROAD_PRODUCT_ID` is correct
3. Ensure Gumroad product is published (not draft)

### Problem: "404" when clicking buttons

**Cause:** Broken links

**Solution:**
1. Check `href` attributes in HTML
2. Ensure all linked pages exist
3. Use relative paths: `about.html` not `https://site.com/about.html`

### Problem: Site looks broken on mobile

**Cause:** CSS not loading or responsive issues

**Solution:**
1. Verify `responsive.css` is linked in HTML
2. Test locally first
3. Check browser console for CSS errors

### Problem: Slow loading

**Cause:** Large files or too many images

**Solution:**
1. Compress images (use tinypng.com)
2. Check file sizes - images should be under 200KB each
3. Verify `products.zip` isn't being loaded on every page

### Problem: Changes not appearing

**Cause:** Browser cache

**Solution:**
1. Hard refresh: `Ctrl+Shift+R` (Windows) or `Cmd+Shift+R` (Mac)
2. Clear browser cache
3. Try incognito/private window

---

## Summary: The Complete Deployment Process

```
1. CREATE products.zip
       ↓
2. DEPLOY website to Netlify (drag & drop)
       ↓
3. CREATE Gumroad account and product
       ↓
4. UPDATE checkout.js with Gumroad product ID
       ↓
5. RE-DEPLOY website
       ↓
6. TEST everything
       ↓
7. (Optional) ADD custom domain
       ↓
8. GO LIVE! 🚀
```

**Time required:** About 30 minutes for first deployment

**Ongoing updates:** About 2 minutes each

---

## Need Help?

- **Netlify documentation:** https://docs.netlify.com
- **Gumroad help:** https://help.gumroad.com
- **Browser issues:** Try Chrome or Firefox

Good luck with your launch!
