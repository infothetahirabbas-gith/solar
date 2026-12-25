# Architecture and Data Model

## Current architecture

Static generation: `generate.py` holds structured content data (categories, subcategories, articles, glossary, states) and templates, and writes plain HTML, CSS and JavaScript. Hosting needs no server runtime, which keeps deployment reliable, fast and crawlable. Search runs client-side over `assets/search-index.json`. Calculators run entirely in the browser.

## Future CMS data model

When credentials exist, move content into PostgreSQL behind a CMS with these entities:

- Category: id, slug, name, nav label, description, icon, sort order, seo title, seo description.
- Subcategory: id, category id, slug, name, description, sort order, seo fields.
- Article: id, slug, title, subtitle, category id, subcategory id, author id, status (draft, in review, scheduled, published, archived), published at, updated at, body, excerpt, reading time, seo fields, canonical override, featured flag.
- Author: id, display name, slug, bio, role, avatar media id. No fabricated personas: real people or the Editorial Team.
- Tag and ArticleTag: many-to-many topical labels.
- Media: id, url, alt text (required), caption, credit, width, height.
- Redirect: id, from path, to path, status code, created at.
- NewsletterSubscriber: id, email, status (pending, confirmed, unsubscribed), consent timestamp, source, double opt-in token hash.
- AdPlacement: id, key, page type, position, enabled, network slot id (filled only with a real account).
- Setting: key, value, updated by, updated at. Secrets live in environment variables, never in the database or repo.
- User and Role: Administrator, Editor, Author, Contributor with least-privilege permissions.

See `prisma-schema-draft.prisma` for a starting schema. It is a draft for planning, not a running database.
