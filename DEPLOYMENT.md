# 🚀 How to Deploy on GitHub Pages - Step by Step Guide

## Method 1: Simple Deployment (Recommended for Beginners)

### Step 1: Create GitHub Account (if you don't have one)
1. Go to [github.com](https://github.com)
2. Sign up for a free account

### Step 2: Create New Repository
1. Click the **"+"** icon in top right corner
2. Select **"New repository"**
3. Fill in:
   - **Repository name**: `math-study-guide` (or any name you like)
   - **Description**: "Engineering Mathematics 1 Study Guide"
   - **Visibility**: Select **"Public"** (required for free GitHub Pages)
   - **DO NOT** check "Initialize with README" (we already have files)
4. Click **"Create repository"**

### Step 3: Upload Files Using GitHub Website

**Option A: Drag and Drop (Easiest)**
1. In your new repository, you'll see a page with upload instructions
2. Click **"uploading an existing file"**
3. Drag and drop ALL these files from your computer:
   - `README.md`
   - `index.md`
   - `01-Matrices.md`
   - `02-Partial-Derivatives.md`
   - `03-Jacobians.md`
   - `04-Multiple-Integrals.md`
   - `05-Vector-Calculus.md`
   - `06-Curve-Tracing.md`
   - `07-Maxima-Minima.md`
   - `08-Expected-Questions.md`
   - `_config.yml`
4. Scroll down and click **"Commit changes"**

**Option B: Create Files One by One**
1. Click **"Add file"** → **"Create new file"**
2. Name it (e.g., `01-Matrices.md`)
3. Copy content from your local file
4. Click **"Commit new file"**
5. Repeat for all files

### Step 4: Enable GitHub Pages
1. In your repository, click **"Settings"** (top menu)
2. Scroll down to **"Pages"** in the left sidebar
3. Under **"Source"**, select:
   - **Branch**: `main` (or `master` if that's your branch)
   - **Folder**: `/ (root)`
4. Click **"Save"**

### Step 5: Access Your Website
1. Wait 1-2 minutes for GitHub to build your site
2. Your website will be available at:
   ```
   https://YOUR_USERNAME.github.io/REPOSITORY_NAME/
   ```
   Example: `https://john123.github.io/math-study-guide/`

3. You can find the exact URL in Settings → Pages

---

## Method 2: Using Git Command Line (Advanced)

If you have Git installed on your computer:

### Step 1: Initialize Git
```bash
cd /Users/aaa/Documents/mth
git init
```

### Step 2: Add All Files
```bash
git add .
```

### Step 3: Commit
```bash
git commit -m "Initial commit - Math study guide"
```

### Step 4: Add Remote Repository
```bash
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
```
(Replace YOUR_USERNAME and YOUR_REPO_NAME with your actual values)

### Step 5: Push to GitHub
```bash
git branch -M main
git push -u origin main
```

### Step 6: Enable GitHub Pages
Follow Step 4 from Method 1 above.

---

## Troubleshooting

### Problem: Pages not showing up
**Solution**: 
- Wait 5-10 minutes (first deployment takes time)
- Check Settings → Pages to see if there are any errors
- Make sure repository is Public

### Problem: Links not working
**Solution**:
- Make sure all `.md` files are in the root directory
- Check that file names match exactly (case-sensitive)

### Problem: Math equations not rendering
**Solution**:
- GitHub Pages uses Jekyll which supports MathJax
- Equations should render automatically
- If not, wait a few minutes for the site to rebuild

### Problem: Want custom domain
**Solution**:
- In Settings → Pages, you can add a custom domain
- You'll need to configure DNS settings with your domain provider

---

## Updating Your Site

### Using Website:
1. Go to your repository on GitHub
2. Click on the file you want to edit
3. Click the pencil icon (✏️) to edit
4. Make changes
5. Click "Commit changes"
6. Site updates automatically in 1-2 minutes

### Using Git:
```bash
# Make changes to files locally
git add .
git commit -m "Updated content"
git push
```

---

## Tips for Better Experience

1. **Use index.md**: This will be your homepage
2. **Keep file names simple**: Use lowercase, no spaces
3. **Use relative links**: `./01-Matrices.md` not absolute paths
4. **Commit regularly**: Save your progress often

---

## Need Help?

- GitHub Docs: [docs.github.com/pages](https://docs.github.com/pages)
- GitHub Support: [support.github.com](https://support.github.com)

---

**Your study guide will be live on the web in just a few minutes! 🎉**

