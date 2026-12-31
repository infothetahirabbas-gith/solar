# Analytics and Advertising Integration Points

Nothing here is connected yet. No IDs are invented in code.

## AdSense placement map (future placements, none shown in the static build)

- Homepage: one reserved slot after Latest Solar Discoveries.
- Category pages: one reserved slot after the article grid.
- Articles: one in-body slot after Key Ideas, one sidebar slot on desktop.
- Controls design for launch: labelled Advertisement, visually separated from editorial, reserved height to prevent layout shift, no ads disguised as navigation or download buttons, density capped per page, disabled on legal and contact pages.

## Analytics points

- GA4: add the measurement ID via environment or template constant once a real property exists; load after consent where required.
- Google Search Console and Bing Webmaster: verify by DNS or meta tag once the real domain is connected; submit sitemap.xml.
- GTM: optional container for tag management once accounts exist.
- AdSense: apply only after the site is live on its real domain with policy pages complete; approval is never promised.

## Security, accessibility, performance notes

- Static output: no server attack surface at launch; future CMS must hash passwords, enforce roles, and keep secrets in environment variables.
- Accessibility: semantic landmarks, skip link, focus-visible outlines, aria labels on controls and visuals, keyboard-operable search overlay and menus, reduced-motion support, responsive from 320px upward.
- Performance: no external images or fonts are required to render; CSS and JS are small local files; ad slots reserve space. Measure with Lighthouse after deployment rather than claiming scores now.
