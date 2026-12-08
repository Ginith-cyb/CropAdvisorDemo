# Publish CropAdvisor with GitHub + Vercel

## Included deployment configuration

- `vercel.json` configures the Vite framework, `npm ci`, `npm run build`, and the `dist` output directory.
- `.github/workflows/ci.yml` verifies the production build on pushes and pull requests to `main`.
- `package-lock.json` pins the npm dependency tree for reproducible installs.
- `.gitignore` excludes local dependencies, build output, and `.env` secrets.

## 1. Create the GitHub repository

1. Sign in to GitHub and create a new **empty** repository. Do not initialize it with a README or license if you will push this folder as-is.
2. Download/extract the `CropAdvisor-github-vercel.zip` bundle, then run the following from the extracted project folder (replace `YOUR-USERNAME` and `YOUR-REPOSITORY`):

```bash
git init
git add .
git commit -m "Prepare CropAdvisor for deployment"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

GitHub may ask you to sign in using its browser/device authentication. Do not put GitHub tokens into project files or commands. Alternatively, upload the extracted project files using GitHub's web interface.

## 2. Deploy from Vercel

1. Sign in to Vercel and choose **Add New → Project**.
2. Import the GitHub repository and authorize access to that repository.
3. Vercel should detect Vite. Confirm these project settings if prompted:
   - Framework preset: **Vite**
   - Install command: `npm ci`
   - Build command: `npm run build`
   - Output directory: `dist`
4. Choose **Deploy**. Vercel will provide a public `https://…vercel.app` URL. Open that URL directly in Chrome, allow microphone permission for that origin, and reload.
5. Future pushes to `main` trigger production deployments; pull requests get preview deployments.

## Secrets and scope

No `.env` or API credentials are required for the current frontend build. Do not commit a real `.env` file. The included `.env.example` contains variable names only. Vercel environment variables should only be added after implementing and deploying the corresponding secure backend provider integration; never place private API keys in `VITE_*` variables or browser code.

This publishes the current **Demo Mode** frontend. Google/Firebase sign-in, Gemini grounded farm advice, Fish Audio voice generation, authenticated cloud storage/sync and offline AI are not configured by this deployment. Live Open-Meteo calls work from the browser when online; the initial dashboard uses labelled demonstration weather. Browser speech recognition availability depends on Chrome, device and connectivity.
