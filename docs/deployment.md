# Deployment Instructions

1. Push this folder to the GitHub repository `solar` under the owner account.
2. In Vercel, import the repository. Framework preset: Other. Build command: none. Output directory: repository root.
3. Deploy and verify the plain production URL: homepage, one category, one article, one calculator, search, sitemap.xml, robots.txt, 404.
4. Connect the real domain. Update BASE in generate.py to the production origin, regenerate, push, and re-verify canonicals and sitemaps.
5. Then, with real credentials only: Search Console and Bing verification, GA4, newsletter provider, contact form delivery, AdSense application.

## Known limitations

Static launch: no CMS, accounts, comments, newsletter delivery, contact delivery or analytics. Search is client-side over a generated index. Canonicals use the production Vercel origin until a custom domain is set. Content library is the 50-article launch set plus daily programme articles from December 30, 2026 (daily_articles.py); subcategories without a dedicated article yet carry substantive guidance and honestly labelled related articles.
