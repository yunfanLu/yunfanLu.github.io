# Homepage Presentation-Layer Rebuild Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the conflicted root-page presentation with one compact academic homepage layout, one profile DOM, and semantic News markup.

**Architecture:** A dedicated Jekyll home layout composes the masthead, one profile partial, and the homepage content. News moves to a data-backed include with explicit date/body elements. `_home.scss` is the sole homepage presentation stylesheet; the legacy `_lab.scss` is removed.

**Tech Stack:** Jekyll, Liquid, Kramdown, Sass, Python unittest, local Chrome headless.

**Spec:** `docs/superpowers/specs/2026-09-02-homepage-presentation-rebuild-design.md`

## Global Constraints

- Preserve all homepage text, URLs, data, navigation routes, and non-homepage pages.
- Use exactly one homepage profile DOM.
- Use a 1320px shared container, 250px/56px desktop grid, 220px/36px tablet grid, and one-column mobile layout below 768px.
- Do not use cards, shadows, gradients, fixed text heights, negative-margin layout, or generic positional News selectors.

---

### Task 1: Add regression contracts for the new homepage boundary

**Files:**
- Modify: `tests/test_academic_layout.py`

**Interfaces:**
- Produces: tests for `layout: home`, exactly one `home-profile.html` include, and `.home-news`-only News CSS.

- [ ] **Step 1: Add the failing structure test**

```python
def test_homepage_has_one_profile_dom_and_scoped_news_styles(self):
    about = (ROOT / "_pages" / "about.md").read_text()
    layout = (ROOT / "_layouts" / "home.html").read_text()
    home_css = (ROOT / "_sass" / "_home.scss").read_text()
    assert "layout: home" in about
    assert layout.count("{% include home-profile.html %}") == 1
    assert "profile-header.html" not in layout
    assert ".home-news" in home_css
    assert "h1 + ul" not in home_css
```

- [ ] **Step 2: Run the test and confirm it fails**

Run: `python3 -m unittest tests/test_academic_layout.py -v`

Expected: FAIL because the dedicated layout and stylesheet do not yet exist.

- [ ] **Step 3: Commit the test**

Run: `git add tests/test_academic_layout.py && git commit -m "test: define homepage rebuild contracts"`

### Task 2: Build one homepage DOM and remove duplicate profile rendering

**Files:**
- Create: `_layouts/home.html`
- Create: `_includes/home-profile.html`
- Modify: `_pages/about.md`
- Modify: `_includes/masthead.html`

**Interfaces:**
- Produces: `.home-container`, `.home-profile`, and `.home-main`.

- [ ] **Step 1: Add `_layouts/home.html`**

```liquid
{% include masthead.html %}
<main class="home-container" role="main">
  <aside class="home-profile">{% include home-profile.html %}</aside>
  <article class="home-main"><section class="home-content">{{ content }}</section></article>
</main>
```

- [ ] **Step 2: Add `_includes/home-profile.html`**

Render one avatar, name, affiliation, research description, and the existing Email/Scholar/GitHub/LinkedIn/ORCID/CV/Research Statement links from `site.author`.

- [ ] **Step 3: Switch only root-page front matter to `layout: home`**

Remove the obsolete `about-me` anchor span and do not edit biography, contact, publications, or URLs.

- [ ] **Step 4: Add a stable `.home-masthead` hook to the masthead wrapper**

```html
<div class="masthead home-masthead">
```

- [ ] **Step 5: Build and verify the rendered root has one profile**

Run: `/opt/homebrew/opt/ruby/bin/bundle exec jekyll build && python3 -m unittest tests/test_academic_layout.py -v`

Expected: root HTML has exactly one `home-profile__name` and no `lab-profile-header`.

- [ ] **Step 6: Commit the DOM rebuild**

Run: `git add _layouts/home.html _includes/home-profile.html _includes/masthead.html _pages/about.md tests/test_academic_layout.py && git commit -m "feat: rebuild homepage structure"`

### Task 3: Replace Markdown-dependent News layout with explicit data markup

**Files:**
- Create: `_data/news.yml`
- Create: `_includes/home-news.html`
- Modify: `_pages/about.md`
- Modify: `tests/test_academic_layout.py`

**Interfaces:**
- Produces: `.home-news__item`, `.home-news__date`, and `.home-news__body` for exactly 16 existing News entries.

- [ ] **Step 1: Add a failing preservation test**

```python
def test_news_data_preserves_count_and_external_urls(self):
    news = (ROOT / "_data" / "news.yml").read_text()
    assert news.count("date:") == 16
    assert "https://evdehaze.github.io/" in news
    assert "https://eventbasemultimodalvision.github.io/" in news
```

- [ ] **Step 2: Run the test and confirm it fails**

Run: `python3 -m unittest tests/test_academic_layout.py -v`

Expected: FAIL because `_data/news.yml` does not exist.

- [ ] **Step 3: Create `_data/news.yml` with every current date and body**

Preserve every News sentence, link, emoji, and inline emphasis exactly.

- [ ] **Step 4: Add `_includes/home-news.html`**

```liquid
<section class="home-news" aria-labelledby="news-heading">
  <h2 id="news-heading">News</h2>
  <ul class="home-news__list">
  {% for item in site.data.news %}
    <li class="home-news__item"><time class="home-news__date">{{ item.date }}</time><div class="home-news__body">{{ item.body | markdownify }}</div></li>
  {% endfor %}
  </ul>
</section>
```

- [ ] **Step 5: Replace only the original News heading/list in `about.md`**

Insert `{% include home-news.html %}`; leave every following Markdown section unchanged.

- [ ] **Step 6: Build and run the data test**

Run: `/opt/homebrew/opt/ruby/bin/bundle exec jekyll build && python3 -m unittest tests/test_academic_layout.py -v`

Expected: PASS with 16 rendered `.home-news__item` elements.

- [ ] **Step 7: Commit the News migration**

Run: `git add _data/news.yml _includes/home-news.html _pages/about.md tests/test_academic_layout.py && git commit -m "feat: add semantic homepage news"`

### Task 4: Implement one scoped responsive stylesheet

**Files:**
- Create: `_sass/_home.scss`
- Delete: `_sass/_lab.scss`
- Modify: `assets/css/main.scss`
- Modify: `tests/test_academic_layout.py`

**Interfaces:**
- Consumes: `.home-masthead`, `.home-container`, `.home-profile`, `.home-main`, and `.home-news`.

- [ ] **Step 1: Add the failing stylesheet contract**

```python
def test_home_css_has_compact_grid_without_legacy_treatment(self):
    css = (ROOT / "_sass" / "_home.scss").read_text()
    for rule in ("max-width: 1320px", "grid-template-columns: 250px minmax(0, 1fr)", "grid-template-columns: 82px minmax(0, 1fr)"):
        assert rule in css
    assert "box-shadow" not in css
    assert "linear-gradient" not in css
```

- [ ] **Step 2: Run the test and confirm it fails**

Run: `python3 -m unittest tests/test_academic_layout.py -v`

Expected: FAIL because `_home.scss` does not exist.

- [ ] **Step 3: Add `_home.scss` and import it from `assets/css/main.scss`**

Use only `.home-*` selectors. Establish the shared header/content container, type scale, normal-flow desktop/tablet/mobile grids, compact profile spacing, and the `.home-news` 82px date/content grid. Do not style generic lists.

- [ ] **Step 4: Delete `_sass/_lab.scss` and replace its import**

```scss
@import "home";
```

- [ ] **Step 5: Build and run style validation**

Run: `python3 -m unittest tests/test_academic_layout.py -v && /opt/homebrew/opt/ruby/bin/bundle exec jekyll build && git diff --check`

Expected: PASS, Jekyll exit 0, no diff-check output.

- [ ] **Step 6: Commit the stylesheet replacement**

Run: `git add assets/css/main.scss _sass/_home.scss _sass/_lab.scss tests/test_academic_layout.py && git commit -m "feat: add compact homepage presentation"`

### Task 5: Verify rendered layout at all required viewports

**Files:**
- Modify: `tests/test_academic_layout.py`
- Verify: `_site/index.html`

**Interfaces:**
- Produces: acceptance evidence for semantic DOM, overflow, and responsive layout.

- [ ] **Step 1: Add a built-homepage assertion**

```python
def test_built_homepage_has_one_profile_and_semantic_news(self):
    html = (ROOT / "_site" / "index.html").read_text()
    assert html.count('class="home-profile__name"') == 1
    assert html.count('class="home-news__item"') == 16
    assert "lab-profile-header" not in html
```

- [ ] **Step 2: Build and run all tests**

Run: `/opt/homebrew/opt/ruby/bin/bundle exec jekyll build && python3 -m unittest tests/test_academic_layout.py -v`

Expected: PASS.

- [ ] **Step 3: Use local Chrome CDP at 1920x1080, 1440x900, 1280x800, and 390x844**

Evaluate `document.documentElement.scrollWidth`, `document.documentElement.clientWidth`, `.home-profile__name` count, and `.home-news__item` count. Require equal widths, one profile, and 16 News items in every viewport.

- [ ] **Step 4: Capture screenshots and inspect typography and alignment**

Confirm no overlap, no horizontal scroll, aligned desktop columns, compact News, desktop first-screen bio plus multiple News rows, and mobile one-column profile/main order.

- [ ] **Step 5: Commit final test changes**

Run: `git add tests/test_academic_layout.py && git commit -m "test: verify rebuilt homepage rendering"`
