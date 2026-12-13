# CallCheck EN — callcheck-en.github.io

An independent lookup site for missed calls in the United States and Canada. It lists the
support number each company or agency publishes, the hours that line is actually answered,
why it tends to call, how to reach a person, and the impersonation patterns that reuse the
same brand.

- **50 numbers**, 20 in Canada and 30 in the United States, across seven categories.
- **5 original guides**: toll-free prefixes, scam vs. legit, CRA/IRS red flags, phone menus,
  and calling back an unknown number.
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
pages, 50 number pages, the guide pages, `sitemap.xml`, `robots.txt` and `404.html`.

## Layout

```
index.html                 home + search
category/{slug}/           seven category listings
number/{slug}/             one page per support number
guide/{slug}/              five guides
about / contact / terms / privacy / 404
assets/style.css, app.js   design and the country/category/search filters
data/numbers.json          the 50 entries
guides_en.py               guide copy
```

## Disclaimer

CallCheck is not affiliated with any bank, airline, carrier, retailer or government agency
listed here. A matching number does not identify a caller: caller ID can be spoofed.
Corrections: hello@harutest.com.
