# Deployment Guide - GitHub & Vercel

## Step 1: Initialize Git Repository

Open terminal in your project folder and run:

```bash
cd c:\Users\Sreeja\OneDrive\Desktop\demoo
git init
git add .
git commit -m "Initial commit: AI Code Generator Chatbot"
```

## Step 2: Create GitHub Repository

1. Go to https://github.com
2. Click "New repository" (+ icon in top right)
3. Name it: `ai-code-generator-chatbot`
4. Keep it Public
5. DON'T initialize with README (we already have one)
6. Click "Create repository"

## Step 3: Push to GitHub

Copy the commands from GitHub and run:

```bash
git remote add origin https://github.com/YOUR_USERNAME/ai-code-generator-chatbot.git
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

## Step 4: Deploy to Vercel

### Option A: Using Vercel Website (Recommended)

1. Go to https://vercel.com
2. Sign up/Login with GitHub
3. Click "Add New" → "Project"
4. Import your GitHub repository: `ai-code-generator-chatbot`
5. Configure:
   - Framework Preset: Other
   - Root Directory: ./
   - Build Command: (leave empty)
   - Output Directory: (leave empty)
6. Add Environment Variable:
   - Key: `GEMINI_API_KEY`
   - Value: `AIzaSyA0xN0TrPX2CfUint2t2rA-b19k6iHKZO4`
7. Click "Deploy"
8. Wait 2-3 minutes
9. Your app will be live at: `https://your-project.vercel.app`

### Option B: Using Vercel CLI

```bash
npm install -g vercel
vercel login
vercel
```

Follow the prompts and add the environment variable when asked.

## Step 5: Test Your Deployment

1. Open the Vercel URL
2. Test the chatbot
3. Click "Share" to get session link
4. Share with others!

## Important Notes

- ⚠️ Vercel uses polling (2-second updates) instead of WebSockets
- ✅ Session sharing works globally (anyone with link can join)
- 🔒 Keep your API key secure (use environment variables)
- 📊 Free tier: 100GB bandwidth, 100 serverless function invocations per day

## Troubleshooting

### Build Failed?
- Check that all files are committed to Git
- Verify `vercel.json` is in root directory
- Check Vercel build logs

### API Key Not Working?
- Go to Vercel Dashboard → Project → Settings → Environment Variables
- Add `GEMINI_API_KEY` with your key
- Redeploy the project

### Session Not Syncing?
- Polling has 2-second delay (normal behavior)
- Refresh the page if issues persist

## Update Your Deployment

After making changes:

```bash
git add .
git commit -m "Your update message"
git push
```

Vercel will automatically redeploy!

## Custom Domain (Optional)

1. Go to Vercel Dashboard → Your Project → Settings → Domains
2. Add your custom domain
3. Follow DNS configuration instructions

---

🎉 Congratulations! Your AI Code Generator is now live!
