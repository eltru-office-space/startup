# Startup Furniture NYC

Static website, deployed by Netlify from `main`. No build step: the repository root is the site.

- `index.html`, product and category pages, `contact.html`, `privacy.html`, `404.html`, `thanks.html`
- `css/`, `js/`, `img/`
- `_build/` holds the Python scripts that generate the product pages. Netlify ignores it. Run them from the repository root, in this order, after editing: `build.py build_bench.py build_sc.py build_chair.py build_table.py build_chairs.py build_home.py build_contact.py`.
- Contact form: Netlify Forms (`name="contact"`).
