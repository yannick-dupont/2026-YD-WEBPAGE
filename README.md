# yannickdupont.com

Static rebuild of the portfolio site (formerly WordPress), hosted on Vercel.

- `content/site.json` — projects, blog post, flipbooks, images
- `content/contact.json` — email, LinkedIn, Etsy
- `build.py` — generates every page's `index.html` (home text, awards and events live at the top of this file)
- `assets/` — CSS, JS, optimized images, PDFs

Edit content, run `python3 build.py`, commit, push. Vercel deploys automatically from `main`; there is no build step on Vercel.
