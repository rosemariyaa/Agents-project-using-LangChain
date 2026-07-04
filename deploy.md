# Deploy to Render (Free Tier)

## Prerequisites

1. A [GitHub](https://github.com) account
2. An [OpenAI API key](https://platform.openai.com/api-keys)
3. A [Render](https://render.com) account

## Steps

### 1. Push to GitHub

```bash
git init
git add .
git commit -m "initial commit"
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

### 2. Create Web Service on Render

1. Go to [Render Dashboard](https://dashboard.render.com)
2. Click **New +** → **Web Service**
3. Connect your GitHub repository
4. Configure:
   - **Name:** `langchain-agent`
   - **Runtime:** Python
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python app.py`
   - **Instance Type:** Free

### 3. Add Environment Variable

1. Go to **Environment** tab
2. Add:
   - **Key:** `OPENAI_API_KEY`
   - **Value:** `sk-proj-xxxxx`
3. Set **Port** to `7860` (Gradio default)

### 4. Deploy

Click **Create Web Service**. Render will build and deploy automatically.

### 5. Access Your App

Once deployed, access at: `https://your-app-name.onrender.com`

## Notes

- Free tier spins down after 15 min inactivity, first request may take 30-50s
- Remove the hardcoded API key from `app.py` before deploying (use Render env vars only)
