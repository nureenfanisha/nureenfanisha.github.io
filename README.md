# Nureen Faiza Anisha — portfolio

Personal academic website, hosted free on GitHub Pages.

## Folder layout

```
index.html        the whole website
images/           photos (see names below)
assets/           your CV PDF
.nojekyll         tells GitHub to serve the files as-is (leave it in place)
```

## Put it online (one time, about 10 minutes)

1. Sign in at github.com and click **New repository**.
2. Name it exactly `YOUR-USERNAME.github.io` (replace with your GitHub username), set it to **Public**, and click **Create repository**.
3. On the new repo page click **uploading an existing file**, drag in everything from this folder (including the `images` and `assets` folders), and click **Commit changes**.
4. Go to **Settings → Pages**. Under *Build and deployment* choose **Deploy from a branch**, branch **main**, folder **/ (root)**, then **Save**.
5. After a minute or two the site is live at `https://YOUR-USERNAME.github.io`.

Tip: GitHub's web uploader skips empty folders. If `images` or `assets` don't appear, upload a photo or the CV into them and they'll be created.

## Add your photos

Upload files with these exact names into `images/`. Each one replaces its placeholder automatically — no code changes.

| File | Where it shows | Suggested size |
|---|---|---|
| `profile.jpg` | Sidebar portrait | 600 × 780 px, portrait |
| `hero-field.jpg` | Wide photo at the top | 1800 × 790 px, landscape |
| `gallery-1.jpg` … `gallery-4.jpg` | Gallery section | 1200 × 900 px |

Keep each photo under about 500 KB so the page loads quickly (squoosh.app is a free compressor). File names are case-sensitive: `Profile.JPG` will not match `profile.jpg`.

## Add your CV

Upload it as `assets/Nureen-Faiza-Anisha-CV.pdf`. Both "Download full CV" buttons point there.

## Editing text

On GitHub, open `index.html`, click the pencil icon, edit, then **Commit changes**. The live site updates within a minute or two.

Anything shown in gold on the site still needs your real information. Search the file for `class="tbc"` to find each one, replace the placeholder text, and delete the `<span class="tbc">…</span>` wrapper.

## Two settings at the bottom of index.html

```js
var DRAFT = true;   // change to false when everything gold is filled in
var EMAIL = "";     // your email, e.g. "name@oregonstate.edu"
```

With `DRAFT = false`, the gold banner and all remaining gold notes disappear from the public site. To see them again while editing, visit `https://YOUR-USERNAME.github.io/?draft`.
