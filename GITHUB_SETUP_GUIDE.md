# 🐙 GitHub Repository Setup Guide

This guide will help you create a separate GitHub repository for your Hugging Face Space deployment project.

## 📋 Prerequisites

- GitHub account ([github.com](https://github.com))
- Git installed on your computer
- Your `hf-space-deployment` project ready (✅ Already done!)

## 🚀 Step-by-Step Instructions

### Step 1: Create Repository on GitHub

1. **Go to GitHub**: Open [github.com](https://github.com) in your browser
2. **Sign in** to your account
3. **Create new repository**:
   - Click the **"+"** button in the top right corner
   - Select **"New repository"**
   - **Repository name**: `sentiment-analysis-hf-space` (or your preferred name)
   - **Description**: `Sentiment Analysis Model for Hugging Face Spaces Deployment`
   - **Visibility**: Choose **Public** (recommended for Hugging Face Spaces)
   - **Important**: **DO NOT** check any of these options:
     - ❌ Add a README file
     - ❌ Add .gitignore
     - ❌ Choose a license
   - Click **"Create repository"**

### Step 2: Connect Local Repository to GitHub

After creating the repository, GitHub will show you setup instructions. Run these commands in your `hf-space-deployment` directory:

#### Option A: Using the Batch Script (Windows)
```cmd
# Run the automated setup script
setup_github_repo.bat
```

#### Option B: Manual Commands
Replace `YOUR_USERNAME` and `YOUR_REPO_NAME` with your actual details:

```cmd
# Add GitHub repository as remote origin
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# Set main branch
git branch -M main

# Push code to GitHub
git push -u origin main
```

#### Option C: Using SSH (if you have SSH keys set up)
```cmd
git remote add origin git@github.com:YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

### Step 3: Verify Setup

After pushing, you should see:
- Your code on GitHub at `https://github.com/YOUR_USERNAME/YOUR_REPO_NAME`
- All files uploaded successfully
- README.md displaying properly

## 🔧 Troubleshooting

### Common Issues and Solutions

#### 1. "Repository already exists" Error
```cmd
# Check current remotes
git remote -v

# Remove existing remote (if needed)
git remote remove origin

# Add new remote
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
```

#### 2. Authentication Issues
```cmd
# Use GitHub CLI (recommended)
gh auth login

# Or use personal access token
# When prompted for password, use your GitHub personal access token
```

#### 3. Branch Issues
```cmd
# Check current branch
git branch

# Switch to main branch
git checkout main

# Or create main branch
git checkout -b main
```

#### 4. Large File Issues
```cmd
# Check file sizes
git ls-files | xargs ls -lh | sort -k5 -hr | head -10

# Remove large files if needed (be careful!)
git rm --cached large_file.txt
git commit -m "Remove large file"
```

## 📁 What Gets Uploaded

Your GitHub repository will contain:

```
sentiment-analysis-hf-space/
├── 📄 README.md               # Project documentation
├── 📄 QUICK_START.md          # Quick start guide
├── 📄 DEPLOYMENT_GUIDE.md     # Detailed deployment guide
├── 📄 GITHUB_SETUP_GUIDE.md   # This file
├── 📄 app.py                  # Hugging Face Spaces entry point
├── 📄 gradio_app.py           # Alternative Gradio interface
├── 📄 requirements.txt        # Python dependencies
├── 📄 Dockerfile             # Container configuration
├── 📄 deploy.sh              # Deployment script
├── 📄 test_model.py          # Test suite
├── 📄 package.json           # Node.js package info
├── 📄 setup.py               # Python package setup
├── 📄 .gitignore             # Git ignore rules
├── 📁 app/
│   └── 📄 main.py            # FastAPI application
├── 📁 models/
│   └── 📄 sentiment_model.py # ML model
└── 📁 data/                  # Data directory
```

## 🌐 Repository Settings

### Recommended Settings

1. **Description**: `Sentiment Analysis Model for Hugging Face Spaces Deployment`
2. **Website**: Your Hugging Face Space URL (after deployment)
3. **Topics**: Add these tags:
   - `sentiment-analysis`
   - `machine-learning`
   - `fastapi`
   - `huggingface-spaces`
   - `nlp`
   - `python`

### Enable Features

1. **Issues**: Enable for bug reports and feature requests
2. **Wiki**: Optional, for additional documentation
3. **Projects**: Optional, for project management

## 🔗 Integration with Hugging Face Spaces

After your code is on GitHub, you can:

1. **Deploy directly from GitHub**:
   - Create a new Hugging Face Space
   - Choose "Repository" option
   - Enter your GitHub repository URL

2. **Automatic updates**:
   - Push changes to GitHub
   - Hugging Face Spaces will automatically rebuild

## 📊 Repository Statistics

After setup, your repository will show:
- ✅ Complete project structure
- ✅ Comprehensive documentation
- ✅ Ready-to-deploy code
- ✅ Professional README with badges
- ✅ Proper .gitignore configuration

## 🎉 Next Steps

1. **Verify upload**: Check all files are on GitHub
2. **Update README**: Customize with your details
3. **Deploy to Hugging Face**: Follow `DEPLOYMENT_GUIDE.md`
4. **Share**: Link your GitHub repo in your Hugging Face Space
5. **Community**: Accept contributions and issues

## 📞 Support

If you encounter issues:

1. **Check GitHub Status**: [status.github.com](https://status.github.com)
2. **GitHub Documentation**: [docs.github.com](https://docs.github.com)
3. **Git Tutorials**: [git-scm.com/doc](https://git-scm.com/doc)

---

**🎉 Congratulations!** Your sentiment analysis model is now ready to be shared with the world on GitHub! 🚀
