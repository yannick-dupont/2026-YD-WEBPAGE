# yannickdupont.com

Static rebuild of the portfolio site (formerly WordPress), hosted on Vercel.

- `content/site.json` — projects, blog post, flipbooks, images
- `content/contact.json` — email, LinkedIn, Etsy
- `build.py` — generates every page's `index.html` (home text, awards and events live at the top of this file)
- `assets/` — CSS, JS, optimized images, PDFs

Edit content, run `python3 build.py`, commit, push. Vercel deploys automatically from `main`; there is no build step on Vercel.

## Writing a blog post

1. Copy `content/posts/_TEMPLATE.md` to `content/posts/YYYY-MM-DD-short-name.md`.
2. Fill in the top section (title, date, category, image, excerpt) and write the post below it in Markdown.
3. Remove the `draft: true` line (drafts are skipped).
4. Put images in `assets/img/` and reference them as `/assets/img/name.webp`.
5. Run `python3 build.py`, commit, push. The post appears at `/blog/short-name/`, on the blog page, on the home page (latest 3) and in `/feed.xml`.
