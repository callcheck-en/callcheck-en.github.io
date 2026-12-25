# CallCheck EN — callcheck-en.github.io

An independent lookup site for missed calls in the United States and Canada. It lists the
support number each company or agency publishes, the hours that line is actually answered,
why it tends to call, how to reach a person, and the impersonation patterns that reuse the
same brand.

- **140 numbers**, 30 in Canada and 110 in the United States, across seven categories.
- **16 original guides**: four complete-guide hubs (US bank fraud lines, Canadian bank and CRA
  numbers, US delivery scams, toll-free 1-800/888 scam check) plus toll-free prefixes, scam vs.
  legit, CRA/IRS red flags, phone menus, calling back an unknown number, reporting scams,
  blocking robocalls, delivery and bank smishing, unknown area codes, call timing, billing
  disputes and caller ID spoofing.
- The biggest US lines carry a hand-written title, meta description and live-person FAQ
  (`KEY_PAGE_SEO` in `build.py`), and every number page ends with a **related-number cluster**
  (same sector, then the key customer-service lines of the same country).
- Each number page adds a **calling-time block**: the sector pattern for quiet and busy
  windows (labelled as a tendency, never as a published wait time), one note about that
  line's own queue, three practical tips and links to the guides that cover it.
- Static site: no framework, no build step at runtime. GitHub Pages serves it from the root.

## How the data is checked

Every number, hour and menu note in `data/numbers.json` was copied from the organisation's own
contact page, help centre or published terms. Where a company prints a number but not its
hours, the entry says `Check official site` rather than guessing. Each page carries its
verification date.

## Build

```bash
python3 build.py
```

`build.py` reads `data/numbers.json` and `guides_en.py` and regenerates the home page, category
pages, 140 number pages, the guide pages, `sitemap.xml`, `robots.txt` and `404.html`.

## Layout

```
index.html                 home + search
category/{slug}/           seven category listings
number/{slug}/             one page per support number
guide/{slug}/              sixteen guides (four complete-guide hubs + twelve practical guides)
about / contact / terms / privacy / 404
assets/style.css, app.js   design and the country/category/search filters
data/numbers.json          the 140 entries, each with hours, menu notes and a timing block
guides_en.py               guide copy (first batch)
guides_en_extra.py         guide copy (second batch)
guides_en_hub.py           complete-guide hubs (comparison tables)
```

## Disclaimer

CallCheck is not affiliated with any bank, airline, carrier, retailer or government agency
listed here. A matching number does not identify a caller: caller ID can be spoofed.
Corrections: hello@harutest.com.
