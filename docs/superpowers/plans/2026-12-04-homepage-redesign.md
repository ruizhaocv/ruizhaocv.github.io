# Homepage Redesign Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the approved editorial homepage with the desert hero, a text-only research agenda, curated work, responsive supporting content, and no unused legacy theme infrastructure.

**Architecture:** Keep Jekyll as the content and build system, but replace the inherited Minimal Mistakes shell with one purpose-built homepage layout. Store homepage copy and links in `_data/home.yml`, render focused Liquid includes, and compile a small SCSS system without jQuery, icon fonts, Susy, Breakpoint, or theme JavaScript.

**Tech Stack:** Jekyll/GitHub Pages, Liquid, Markdown, YAML, semantic HTML, SCSS, Python standard-library structural tests.

## Global Constraints

- Work only in `/Users/ruizhao/Documents/ruizhaocv-homepage-v2` on `redesign/homepage-v2`.
- Never modify, merge into, or push `master`.
- Keep the desert photograph natural; do not add technical overlays.
- Research directions are text-only: no icons, diagrams, schematics, or decorative graphics.
- Use warm ivory `#F7F4EE`, charcoal `#20201E`, sandstone `#B87352`, cobalt `#2457D6`, and low-opacity charcoal rules.
- Use system serif, sans-serif, and monospace stacks; add no external font dependency.
- Keep publication facts and links aligned with `_pages/includes/pub.md`.
- Add no JavaScript dependency; the mobile menu uses native `<details>`.
- Body text is at least 16px and interactive colors meet WCAG AA.
- Commit messages must be short, natural, and product-focused, with no tool attribution, generated-by text, or co-author trailers.
- Create commits with `git commit-tree`, then inspect the complete message before pushing.

---

### Task 1: Replace the inherited page shell

**Files:**
- Create: `_layouts/home.html`
- Create: `_includes/site-header.html`
- Create: `_includes/site-footer.html`
- Create: `_data/home.yml`
- Create: `_sass/_tokens.scss`
- Create: `_sass/_layout.scss`
- Create: `tests/homepage_structure_test.py`
- Modify: `_includes/head.html`
- Modify: `_config.yml`
- Modify: `_pages/about.md`
- Modify: `_sass/_base.scss`
- Modify: `assets/css/main.scss`
- Modify: `.gitignore`

**Interfaces:**
- Consumes: `site.author`, `site.data.home.navigation`, `_includes/seo.html`, and `_includes/analytics.html`.
- Produces: the semantic `home` layout, `#main-content`, `.site-header`, `.site-footer`, and a buildable foundation for later homepage sections.

- [ ] **Step 1: Prepare the locked Jekyll environment**

Run:

```bash
gem install --user-install bundler -v 2.2.19
bundle _2.2.19_ config set --local path vendor/bundle
bundle _2.2.19_ install
```

Expected: Bundler 2.2.19 resolves the existing `Gemfile.lock` and installs dependencies under `vendor/bundle`.

- [ ] **Step 2: Ignore local build and preview state**

Append these exact entries to `.gitignore`:

```gitignore
.bundle/
.superpowers/
vendor/
```

- [ ] **Step 3: Write the shell structure test**

Create `tests/homepage_structure_test.py`:

```python
from html.parser import HTMLParser
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "_site" / "index.html"


class HomepageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.classes: set[str] = set()
        self.image_alts: list[str] = []
        self.images_without_alt: list[str] = []
        self.scripts: list[str] = []
        self.text_parts: list[str] = []
        self.hrefs: list[str] = []

    @property
    def text(self) -> str:
        return " ".join(" ".join(self.text_parts).split())

    def handle_starttag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        attributes = dict(attrs)
        if element_id := attributes.get("id"):
            self.ids.add(element_id)
        if class_names := attributes.get("class"):
            self.classes.update(class_names.split())
        if tag == "img":
            alt = attributes.get("alt")
            if alt:
                self.image_alts.append(alt)
            else:
                self.images_without_alt.append(attributes.get("src", "<missing src>"))
        if tag == "script" and (src := attributes.get("src")):
            self.scripts.append(src)
        if tag == "a" and (href := attributes.get("href")):
            self.hrefs.append(href)

    def handle_data(self, data: str) -> None:
        if data.strip():
            self.text_parts.append(data)


class HomepageStructureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        if not INDEX.exists():
            raise AssertionError("Run `bundle exec jekyll build` before this test")
        cls.parser = HomepageParser()
        cls.parser.feed(INDEX.read_text(encoding="utf-8"))

    def test_uses_the_clean_homepage_shell(self) -> None:
        self.assertIn("main-content", self.parser.ids)
        self.assertIn("site-header", self.parser.classes)
        self.assertIn("site-footer", self.parser.classes)
        self.assertNotIn("masthead", self.parser.classes)
        self.assertNotIn("sidebar", self.parser.classes)


if __name__ == "__main__":
    unittest.main()
```

- [ ] **Step 4: Build the current site and verify the test fails**

Run:

```bash
bundle _2.2.19_ exec jekyll build
python3 -m unittest tests/homepage_structure_test.py -v
```

Expected: the Jekyll build succeeds, then `test_uses_the_clean_homepage_shell` fails because the inherited layout still emits `.masthead` and `.sidebar`.

- [ ] **Step 5: Add the homepage data contract**

Create `_data/home.yml` with the initial navigation:

```yaml
navigation:
  - label: About
    url: "#about"
  - label: Research
    url: "#research"
  - label: Publications
    url: "#publications"
  - label: News
    url: "#news"
  - label: Scholar
    url: "https://scholar.google.com.hk/citations?user=wYs7vogAAAAJ"
    external: true
```

Do not add a CV link because the repository does not contain a CV file. A CV item can be added later when a valid asset or URL exists.

- [ ] **Step 6: Create the semantic layout**

Create `_layouts/home.html`:

```html
---
---
<!doctype html>
<html lang="en">
  <head>
    {% include head.html %}
  </head>
  <body class="home-page">
    <a class="skip-link" href="#main-content">Skip to content</a>
    {% include site-header.html %}
    <main id="main-content">
      {{ content }}
    </main>
    {% include site-footer.html %}
    {% include analytics.html %}
  </body>
</html>
```

Create `_includes/site-header.html`:

```html
<header class="site-header">
  <nav class="site-nav shell" aria-label="Primary navigation">
    <a class="site-nav__brand" href="{{ '/' | relative_url }}">RZ</a>
    <ul class="site-nav__links">
      {% for item in site.data.home.navigation %}
        <li>
          <a href="{{ item.url }}"{% if item.external %} target="_blank" rel="noreferrer"{% endif %}>
            {{ item.label }}
          </a>
        </li>
      {% endfor %}
    </ul>
    <details class="site-nav__menu">
      <summary>Menu</summary>
      <ul>
        {% for item in site.data.home.navigation %}
          <li>
            <a href="{{ item.url }}"{% if item.external %} target="_blank" rel="noreferrer"{% endif %}>
              {{ item.label }}
            </a>
          </li>
        {% endfor %}
      </ul>
    </details>
  </nav>
</header>
```

Create `_includes/site-footer.html`:

```html
<footer class="site-footer">
  <div class="shell site-footer__inner">
    <p>Rui Zhao · Generative AI Research</p>
    <nav aria-label="Academic profiles">
      <a href="{{ site.author.googlescholar }}" target="_blank" rel="noreferrer">Google Scholar</a>
      <a href="https://github.com/{{ site.author.github }}" target="_blank" rel="noreferrer">GitHub</a>
      <a href="https://www.linkedin.com/in/{{ site.author.linkedin }}" target="_blank" rel="noreferrer">LinkedIn</a>
    </nav>
  </div>
</footer>
```

- [ ] **Step 7: Simplify the document head**

Replace `_includes/head.html` with:

```html
<meta charset="utf-8">
{% include seo.html %}
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#F7F4EE">
<link rel="apple-touch-icon" sizes="180x180" href="{{ '/images/apple-touch-icon.png' | relative_url }}">
<link rel="icon" type="image/png" sizes="32x32" href="{{ '/images/favicon-32x32.png' | relative_url }}">
<link rel="icon" type="image/png" sizes="16x16" href="{{ '/images/favicon-16x16.png' | relative_url }}">
<link rel="manifest" href="{{ '/images/site.webmanifest' | relative_url }}">
<link rel="stylesheet" href="{{ '/assets/css/main.css' | relative_url }}">
```

- [ ] **Step 8: Add the base style system**

Create `_sass/_tokens.scss`:

```scss
$ivory: #f7f4ee;
$paper: #fffdf8;
$ink: #20201e;
$muted-ink: #66625d;
$sandstone: #b87352;
$sandstone-text: #87412c;
$cobalt: #2457d6;
$rule: rgba($ink, 0.16);
$serif: "Iowan Old Style", "Palatino Linotype", Palatino, Georgia, serif;
$sans: Inter, ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
$mono: "SFMono-Regular", Consolas, "Liberation Mono", monospace;
$content-width: 76rem;
```

Replace `_sass/_base.scss` with a small reset, readable defaults, and focus states:

```scss
*,
*::before,
*::after {
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
}

body {
  margin: 0;
  color: $ink;
  background: $ivory;
  font: 400 1rem/1.65 $sans;
  text-rendering: optimizeLegibility;
}

img {
  display: block;
  max-width: 100%;
}

a {
  color: $cobalt;
  text-underline-offset: 0.18em;
}

a:hover {
  text-decoration-thickness: 2px;
}

:focus-visible {
  outline: 3px solid $cobalt;
  outline-offset: 3px;
}

.skip-link {
  position: fixed;
  top: 0.75rem;
  left: 0.75rem;
  z-index: 100;
  padding: 0.65rem 0.9rem;
  color: $paper;
  background: $ink;
  transform: translateY(-160%);
}

.skip-link:focus {
  transform: translateY(0);
}
```

Create `_sass/_layout.scss` with the shell, header, footer, and native mobile menu:

```scss
.shell {
  width: min(calc(100% - 2rem), $content-width);
  margin-inline: auto;
}

.site-header {
  position: sticky;
  top: 0;
  z-index: 20;
  border-bottom: 1px solid $rule;
  background: rgba($ivory, 0.96);
}

.site-nav {
  display: flex;
  min-height: 4.25rem;
  align-items: center;
  justify-content: space-between;
}

.site-nav__brand {
  color: $ink;
  font: 600 1.35rem/1 $serif;
  text-decoration: none;
}

.site-nav__links,
.site-nav__menu ul {
  margin: 0;
  padding: 0;
  list-style: none;
}

.site-nav__links {
  display: flex;
  gap: 1.5rem;
}

.site-nav__links a,
.site-nav__menu a {
  color: $ink;
  font-size: 0.85rem;
  text-decoration: none;
}

.site-nav__menu {
  display: none;
}

.site-footer {
  margin-top: 6rem;
  border-top: 1px solid $rule;
}

.site-footer__inner {
  display: flex;
  justify-content: space-between;
  gap: 2rem;
  padding-block: 2rem;
  color: $muted-ink;
  font-size: 0.85rem;
}

.site-footer__inner p {
  margin: 0;
}

.site-footer__inner nav {
  display: flex;
  gap: 1rem;
}

@media (max-width: 44rem) {
  .site-nav__links {
    display: none;
  }

  .site-nav__menu {
    display: block;
    position: relative;
  }

  .site-nav__menu ul {
    position: absolute;
    right: 0;
    min-width: 11rem;
    padding: 0.75rem;
    border: 1px solid $rule;
    background: $paper;
  }

  .site-nav__menu a {
    display: block;
    padding: 0.55rem;
  }

  .site-footer__inner,
  .site-footer__inner nav {
    flex-direction: column;
  }
}
```

Replace `assets/css/main.scss` with:

```scss
---
---

@import "tokens";
@import "base";
@import "layout";
```

- [ ] **Step 9: Point the homepage at the new shell**

Change the page default in `_config.yml` from `layout: default` to `layout: home`. Add `docs`, `tests`, `scripts`, `images/image.png`, `.bundle`, and `vendor` to the existing `exclude` list.

Replace `_pages/about.md` temporarily with:

```markdown
---
permalink: /
title: ""
excerpt: "Rui Zhao builds omni world models at the intersection of generative AI, vision, and language."
author_profile: false
redirect_from:
  - /about/
  - /about.html
---

<div class="shell">
  <h1>Rui Zhao</h1>
</div>
```

- [ ] **Step 10: Build and verify the clean shell**

Run:

```bash
bundle _2.2.19_ exec jekyll build
python3 -m unittest tests/homepage_structure_test.py -v
```

Expected: Jekyll exits 0 and the single structure test passes.

- [ ] **Step 11: Create and inspect the first implementation commit**

Run:

```bash
git add .gitignore _config.yml _layouts/home.html _includes/head.html \
  _includes/site-header.html _includes/site-footer.html _data/home.yml \
  _pages/about.md _sass/_tokens.scss _sass/_base.scss _sass/_layout.scss \
  assets/css/main.scss tests/homepage_structure_test.py
parent=$(git rev-parse HEAD)
tree=$(git write-tree)
commit=$(printf '%s\n' 'refactor: add a clean homepage shell' | git commit-tree "$tree" -p "$parent")
git update-ref refs/heads/redesign/homepage-v2 "$commit" "$parent"
git show -s --format=fuller HEAD
```

Expected: the commit body contains only `refactor: add a clean homepage shell`.

---

### Task 2: Build the desert hero and typographic research agenda

**Files:**
- Create: `_includes/home/hero.html`
- Create: `_includes/home/research-agenda.html`
- Create: `_sass/_home.scss`
- Create: `scripts/optimize_hero.py`
- Create: `images/image.png`
- Create: `images/hero-desert.webp`
- Create: `images/hero-desert.jpg`
- Modify: `_data/home.yml`
- Modify: `_pages/about.md`
- Modify: `assets/css/main.scss`
- Modify: `tests/homepage_structure_test.py`

**Interfaces:**
- Consumes: `site.data.home.hero`, `site.data.home.research`, and the approved source image at `/Users/ruizhao/Documents/ruizhaocv.github.io/images/image.png`.
- Produces: `#home`, `#research`, `.hero`, and four `.research-direction` elements.

- [ ] **Step 1: Extend the structure test**

Add these methods to `HomepageStructureTest`:

```python
    def test_hero_states_the_research_identity(self) -> None:
        self.assertIn("home", self.parser.ids)
        self.assertIn("Building omni world models", self.parser.text)
        self.assertIn(
            "Generative models that understand, simulate, and interact with the visual world.",
            self.parser.text,
        )

    def test_research_agenda_is_complete(self) -> None:
        self.assertIn("research", self.parser.ids)
        for title in (
            "Intervention",
            "Autonomy",
            "Omni-modality",
            "Efficiency & Downstream",
        ):
            self.assertIn(title, self.parser.text)
```

- [ ] **Step 2: Verify the new tests fail**

Run the build and test commands from Task 1.

Expected: the shell test passes; hero and research tests fail because the sections do not exist.

- [ ] **Step 3: Add the approved homepage content**

Extend `_data/home.yml` with:

```yaml
hero:
  eyebrow: "NUS · GENERATIVE AI"
  title: "Building omni world models"
  description: "Generative models that understand, simulate, and interact with the visual world."
  image_webp: "/images/hero-desert.webp"
  image_fallback: "/images/hero-desert.jpg"
  image_alt: "Rui Zhao standing in the Wadi Rum desert with sandstone mountains in the background."

research:
  eyebrow: "Research Agenda"
  title: "Four capabilities toward omni world models."
  directions:
    - number: "01"
      title: "Intervention"
      thesis: "Steering virtual worlds in human-desired ways."
      projects:
        - name: "P-Flow"
          url: "https://github.com/showlab/P-Flow"
        - name: "MotionDirector"
          url: "https://showlab.github.io/MotionDirector/"
    - number: "02"
      title: "Autonomy"
      thesis: "Enabling generative models to evolve and improve themselves."
      projects:
        - name: "EvolveDirector"
          url: "https://github.com/showlab/EvolveDirector"
        - name: "DoraCycle"
          url: "https://github.com/showlab/DoraCycle"
    - number: "03"
      title: "Omni-modality"
      thesis: "Unifying vision and language in one generative framework."
      projects:
        - name: "DoraCycle"
          url: "https://github.com/showlab/DoraCycle"
        - name: "FlowInOne"
          url: "https://csu-jpg.github.io/FlowInOne.github.io/"
    - number: "04"
      title: "Efficiency & Downstream"
      thesis: "Faster generation and actionable world knowledge."
      projects:
        - name: "Glance"
          url: "https://zhuobaidong.github.io/Glance/"
        - name: "Dream.exe"
          url: "https://github.com/showlab/Dream.exe"
```

- [ ] **Step 4: Add the source photograph through Git**

Run:

```bash
blob=$(git hash-object -w /Users/ruizhao/Documents/ruizhaocv.github.io/images/image.png)
git update-index --add --cacheinfo 100644,"$blob",images/image.png
git checkout-index --force -- images/image.png
```

Expected: `images/image.png` appears in the redesign worktree and is staged without changing the original workspace.

- [ ] **Step 5: Generate optimized hero formats**

Create `scripts/optimize_hero.py`:

```python
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
source = ROOT / "images" / "image.png"
webp = ROOT / "images" / "hero-desert.webp"
jpeg = ROOT / "images" / "hero-desert.jpg"

with Image.open(source) as image:
    rgb = image.convert("RGB")
    rgb.save(webp, format="WEBP", quality=86, method=6)
    rgb.save(jpeg, format="JPEG", quality=88, optimize=True, progressive=True)
```

Run:

```bash
python3 scripts/optimize_hero.py
```

Expected: Pillow creates a WebP primary asset and an optimized progressive JPEG fallback at 1016×685.

- [ ] **Step 6: Create the hero and research includes**

Create `_includes/home/hero.html`:

```html
<section class="hero shell" id="home" aria-labelledby="hero-title">
  <picture class="hero__media">
    <source srcset="{{ site.data.home.hero.image_webp | relative_url }}" type="image/webp">
    <img
      class="hero__image"
      src="{{ site.data.home.hero.image_fallback | relative_url }}"
      alt="{{ site.data.home.hero.image_alt }}"
      width="1016"
      height="685"
      fetchpriority="high"
    >
  </picture>
  <div class="hero__copy">
    <p class="eyebrow">{{ site.data.home.hero.eyebrow }}</p>
    <h1 id="hero-title">{{ site.data.home.hero.title }}</h1>
    <p>{{ site.data.home.hero.description }}</p>
  </div>
</section>
```

Create `_includes/home/research-agenda.html`:

```html
<section class="research shell" id="research" aria-labelledby="research-title">
  <header class="section-heading">
    <p class="eyebrow">{{ site.data.home.research.eyebrow }}</p>
    <h2 id="research-title">{{ site.data.home.research.title }}</h2>
  </header>
  <div class="research__grid">
    {% for direction in site.data.home.research.directions %}
      <article class="research-direction">
        <p class="research-direction__number">{{ direction.number }}</p>
        <h3>{{ direction.title }}</h3>
        <p>{{ direction.thesis }}</p>
        <p class="research-direction__projects">
          {% for project in direction.projects %}
            <a href="{{ project.url }}" target="_blank" rel="noreferrer">{{ project.name }}</a>{% unless forloop.last %}, {% endunless %}
          {% endfor %}
        </p>
      </article>
    {% endfor %}
  </div>
</section>
```

Replace the temporary body in `_pages/about.md` with:

```liquid
{% include home/hero.html %}
{% include home/research-agenda.html %}
```

- [ ] **Step 7: Style the approved first viewport**

Create `_sass/_home.scss` with the hero and research layout:

```scss
.hero {
  position: relative;
  min-height: clamp(25rem, 52vh, 38rem);
  overflow: hidden;
  background: #d7ad91;
}

.hero::after {
  content: "";
  position: absolute;
  inset: 0 0 0 43%;
  background: linear-gradient(90deg, transparent, rgba($ivory, 0.78));
  pointer-events: none;
}

.hero__media,
.hero__image {
  display: block;
  width: 100%;
  height: 100%;
  min-height: inherit;
}

.hero__image {
  object-fit: cover;
  object-position: center;
}

.hero__copy {
  position: absolute;
  top: 50%;
  right: clamp(2rem, 7vw, 6.5rem);
  z-index: 1;
  width: min(42%, 32rem);
  color: $ink;
  transform: translateY(-50%);
}

.eyebrow {
  margin: 0 0 0.75rem;
  font: 600 0.72rem/1.4 $mono;
  letter-spacing: 0.2em;
  text-transform: uppercase;
}

.hero h1,
.section-heading h2 {
  margin: 0;
  font-family: $serif;
  font-weight: 400;
  letter-spacing: -0.035em;
}

.hero h1 {
  max-width: 10ch;
  font-size: clamp(3rem, 6vw, 5.75rem);
  line-height: 0.95;
}

.hero__copy > p:last-child {
  max-width: 38rem;
  margin: 1.5rem 0 0;
  font-size: clamp(1rem, 1.4vw, 1.2rem);
}

.research {
  padding-block: clamp(3.5rem, 7vw, 6.5rem);
}

.section-heading h2 {
  max-width: 20ch;
  font-size: clamp(2.35rem, 4.4vw, 4.5rem);
  line-height: 1;
}

.research__grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  margin-top: 3rem;
  border-top: 1px solid $rule;
}

.research-direction {
  min-width: 0;
  padding: 1.5rem 1.5rem 0;
  border-left: 1px solid $rule;
}

.research-direction:first-child {
  padding-left: 0;
  border-left: 0;
}

.research-direction__number {
  margin: 0;
  color: $sandstone;
  font: 400 clamp(2.25rem, 3vw, 3.25rem)/1 $serif;
}

.research-direction h3 {
  margin: 1rem 0 0.65rem;
  font-size: 0.9rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.research-direction > p {
  color: $muted-ink;
}

.research-direction__projects a {
  font-size: 0.9rem;
}

@media (max-width: 58rem) {
  .hero__copy {
    width: 48%;
    right: 2rem;
  }

  .research__grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .research-direction:nth-child(3) {
    padding-left: 0;
    border-left: 0;
  }
}

@media (max-width: 44rem) {
  .hero {
    min-height: 0;
    overflow: visible;
  }

  .hero::after {
    display: none;
  }

  .hero__image {
    min-height: 24rem;
    object-position: 31% center;
  }

  .hero__copy {
    position: static;
    width: auto;
    padding: 2rem 1.25rem 2.5rem;
    color: $ink;
    background: $paper;
    transform: none;
    text-shadow: none;
  }

  .hero h1 {
    font-size: clamp(2.75rem, 13vw, 4.25rem);
  }

  .research__grid {
    grid-template-columns: 1fr;
  }

  .research-direction,
  .research-direction:first-child,
  .research-direction:nth-child(3) {
    padding: 1.5rem 0;
    border-left: 0;
    border-bottom: 1px solid $rule;
  }
}
```

Add `@import "home";` after `@import "layout";` in `assets/css/main.scss`.

- [ ] **Step 8: Build and verify**

Run the build and test commands from Task 1.

Expected: all three tests pass, the built page contains four research directions, and no JavaScript is needed.

- [ ] **Step 9: Commit the hero and research agenda**

Run:

```bash
git add -A
parent=$(git rev-parse HEAD)
tree=$(git write-tree)
commit=$(printf '%s\n' 'feat: add the hero and research agenda' | git commit-tree "$tree" -p "$parent")
git update-ref refs/heads/redesign/homepage-v2 "$commit" "$parent"
git show -s --format=fuller HEAD
```

Inspect with `git show -s --format=fuller HEAD`.

---

### Task 3: Add selected work and supporting academic content

**Files:**
- Create: `_includes/home/selected-work.html`
- Create: `_sass/_publications.scss`
- Rename: `_pages/includes/honers.md` to `_pages/includes/honors.md`
- Modify: `_data/home.yml`
- Modify: `_pages/about.md`
- Modify: `_pages/includes/intro.md`
- Modify: `_pages/includes/news.md`
- Modify: `_pages/includes/pub.md`
- Modify: `_pages/includes/academic_service.md`
- Modify: `assets/css/main.scss`
- Modify: `tests/homepage_structure_test.py`

**Interfaces:**
- Consumes: verified publication metadata and links from `_pages/includes/pub.md`.
- Produces: `#selected-work`, `#about`, `#news`, `#publications`, `#honors`, `#academic-service`, and the Pale Blue Dot coda.

- [ ] **Step 1: Add content coverage tests**

Add:

```python
    def test_selected_work_and_supporting_sections_exist(self) -> None:
        for section_id in (
            "selected-work",
            "about",
            "news",
            "publications",
            "honors",
            "academic-service",
        ):
            self.assertIn(section_id, self.parser.ids)
        for project in ("P-Flow", "DoraCycle", "EvolveDirector"):
            self.assertIn(project, self.parser.text)
```

Build and run the test. Expected: this new test fails on the missing sections.

- [ ] **Step 2: Add verified selected-work data**

Append to `_data/home.yml`:

```yaml
selected_work:
  eyebrow: "Selected Work"
  title: "Research in focus."
  items:
    - title: "P-Flow: Prompting Visual Effects Generation"
      venue: "CVPR 2026"
      summary: "Prompting controllable visual-effects generation through optimized textual and visual context."
      image: "/images/P-Flow_method.png"
      image_alt: "Overview of the P-Flow visual-effects generation framework."
      links:
        - label: "arXiv"
          url: "https://arxiv.org/abs/2603.22091"
        - label: "GitHub"
          url: "https://github.com/showlab/P-Flow"
    - title: "DoraCycle: Domain-Oriented Adaptation of Unified Generative Model in Multimodal Cycles"
      venue: "CVPR 2025"
      summary: "Domain-oriented adaptation through multimodal generation cycles."
      image: "/images/DoraCycle_teaser.png"
      image_alt: "Overview of the DoraCycle multimodal adaptation cycle."
      links:
        - label: "arXiv"
          url: "https://arxiv.org/abs/2503.03651"
        - label: "GitHub"
          url: "https://github.com/showlab/DoraCycle"
    - title: "EvolveDirector: Approaching Advanced Text-to-Image Generation with Large Vision-Language Models"
      venue: "NeurIPS 2024"
      summary: "Advancing text-to-image generation with large vision-language models."
      image: "/images/EvolveDirector.png"
      image_alt: "Overview of the EvolveDirector generation and feedback process."
      links:
        - label: "arXiv"
          url: "https://arxiv.org/abs/2410.07133"
        - label: "GitHub"
          url: "https://github.com/showlab/EvolveDirector"
```

- [ ] **Step 3: Create the selected-work include**

Create `_includes/home/selected-work.html`:

```html
<section class="selected-work shell" id="selected-work" aria-labelledby="selected-work-title">
  <header class="section-heading">
    <p class="eyebrow">{{ site.data.home.selected_work.eyebrow }}</p>
    <h2 id="selected-work-title">{{ site.data.home.selected_work.title }}</h2>
  </header>
  <div class="selected-work__grid">
    {% for item in site.data.home.selected_work.items %}
      <article class="work-card">
        <img src="{{ item.image | relative_url }}" alt="{{ item.image_alt }}" loading="lazy">
        <div class="work-card__body">
          <p class="work-card__venue">{{ item.venue }}</p>
          <h3>{{ item.title }}</h3>
          <p>{{ item.summary }}</p>
          <p class="work-card__links">
            {% for link in item.links %}
              <a href="{{ link.url }}" target="_blank" rel="noreferrer">{{ link.label }}</a>
            {% endfor %}
          </p>
        </div>
      </article>
    {% endfor %}
  </div>
</section>
```

- [ ] **Step 4: Simplify the biography and section headings**

Replace `_pages/includes/intro.md` with the biography and collaboration text only:

```markdown
I am a final-year Ph.D. candidate in [Show Lab](https://sites.google.com/view/showlab) at the National University of Singapore, supervised by Prof. [Mike Shou](https://sites.google.com/view/showlab). I received my bachelor's and master's degrees from the Image Processing Center at Beihang University, supervised by Prof. [Zhenwei Shi](https://levir.buaa.edu.cn/) and working closely with Prof. [Zhengxia Zou](https://zhengxiazou.github.io/).

I am open to new ideas, discussions, and collaborations. Feel free to reach out at rui.zhao [at] u.nus.edu.
```

The duplicated four-direction bullet list is removed because `_data/home.yml` is now its source of truth.

Change the headings in the content files to level two:

```markdown
## News
## Publications
## Selected Honors
## Academic Service
```

Rename `honers.md` to `honors.md`.

- [ ] **Step 5: Compose the complete page**

After the two existing homepage includes in `_pages/about.md`, add:

```liquid
{% include home/selected-work.html %}

<section class="content-section shell" id="about">
  <p class="eyebrow">About</p>
  <h2>Background and research</h2>
  <div class="prose" markdown="1">
{% include_relative includes/intro.md %}
  </div>
</section>

<section class="content-section shell" id="news" markdown="1">
{% include_relative includes/news.md %}
</section>

<section class="content-section shell publications" id="publications" markdown="1">
{% include_relative includes/pub.md %}
</section>

<div class="content-pair shell">
  <section class="content-section" id="honors" markdown="1">
{% include_relative includes/honors.md %}
  </section>
  <section class="content-section" id="academic-service" markdown="1">
{% include_relative includes/academic_service.md %}
  </section>
</div>

<figure class="coda shell">
  <blockquote>“The Earth is the cradle of the mind, but one cannot live in the cradle forever.”</blockquote>
  <figcaption>— Konstantin Tsiolkovsky</figcaption>
  <img src="{{ '/images/blue_dot.jpg' | relative_url }}" alt="Earth photographed as a pale blue dot by Voyager 1." loading="lazy">
</figure>
```

Remove the old inline ClustrMaps script and duplicated quote from the page.

- [ ] **Step 6: Style selected work and existing publication content**

Create `_sass/_publications.scss` with:

```scss
.selected-work,
.content-section,
.coda {
  padding-block: clamp(3.5rem, 7vw, 6.5rem);
  border-top: 1px solid $rule;
}

.selected-work__grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1px;
  margin-top: 2.5rem;
  background: $rule;
  border: 1px solid $rule;
}

.work-card {
  min-width: 0;
  background: $paper;
}

.work-card > img {
  width: 100%;
  aspect-ratio: 16 / 9;
  object-fit: contain;
  background: #fff;
}

.work-card__body {
  padding: 1.35rem;
}

.work-card__venue {
  color: $sandstone-text;
  font: 600 0.72rem/1.4 $mono;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.work-card h3 {
  margin: 0.6rem 0;
  font: 400 1.2rem/1.25 $serif;
}

.work-card__links {
  display: flex;
  gap: 1rem;
}

.content-section > h2,
.prose > h2 {
  margin: 0 0 1.5rem;
  font: 400 clamp(2rem, 3.6vw, 3.5rem)/1 $serif;
}

.content-section li {
  margin-block: 0.55rem;
}

.content-pair {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: clamp(2rem, 6vw, 6rem);
}

.paper-box {
  display: grid;
  grid-template-columns: minmax(13rem, 0.8fr) minmax(0, 1.7fr);
  gap: 2rem;
  align-items: center;
  padding-block: 2.25rem;
  border-top: 1px solid $rule;
}

.paper-box-image {
  position: relative;
}

.paper-box-image img {
  width: 100%;
  max-height: 15rem;
  object-fit: contain;
  background: #fff;
}

.paper-box-text {
  min-width: 0;
}

.badge {
  position: absolute;
  z-index: 1;
  top: 0.65rem;
  left: 0;
  padding: 0.35rem 0.6rem;
  color: $paper;
  background: $ink;
  font: 600 0.68rem/1 $mono;
}

.coda {
  text-align: center;
}

.coda blockquote {
  margin: 0 auto;
  max-width: 32ch;
  font: italic 400 clamp(1.7rem, 3.3vw, 3rem)/1.2 $serif;
}

.coda img {
  width: min(100%, 38rem);
  margin: 2rem auto 0;
}

@media (max-width: 58rem) {
  .selected-work__grid {
    grid-template-columns: 1fr;
  }

  .paper-box {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 44rem) {
  .content-pair {
    grid-template-columns: 1fr;
    gap: 0;
  }
}
```

Add `@import "publications";` after `@import "home";` in `assets/css/main.scss`.

- [ ] **Step 7: Build, test, and inspect publication facts**

Run:

```bash
bundle _2.2.19_ exec jekyll build
python3 -m unittest tests/homepage_structure_test.py -v
rg -n "P-Flow|DoraCycle|EvolveDirector" _data/home.yml _pages/includes/pub.md
```

Expected: all tests pass, and the selected-work title, venue, year, and links agree with the publication file.

- [ ] **Step 8: Commit the content sections**

Run:

```bash
git add -A
parent=$(git rev-parse HEAD)
tree=$(git write-tree)
commit=$(printf '%s\n' 'feat: add selected work and academic sections' | git commit-tree "$tree" -p "$parent")
git update-ref refs/heads/redesign/homepage-v2 "$commit" "$parent"
git show -s --format=fuller HEAD
```

---

### Task 4: Harden responsive behavior, accessibility, and local links

**Files:**
- Modify: `_pages/includes/pub.md`
- Modify: `_sass/_base.scss`
- Modify: `_sass/_layout.scss`
- Modify: `_sass/_home.scss`
- Modify: `_sass/_publications.scss`
- Modify: `_sass/_print.scss`
- Modify: `tests/homepage_structure_test.py`

**Interfaces:**
- Consumes: the complete semantic page from Tasks 1–3.
- Produces: keyboard-visible focus, reduced-motion behavior, mobile art direction, printable content, valid local asset references, and descriptive image alternatives.

- [ ] **Step 1: Add accessibility and dependency tests**

Add:

```python
    def test_images_have_alternative_text(self) -> None:
        self.assertEqual([], self.parser.images_without_alt)
        self.assertNotIn("sym", self.parser.image_alts)

    def test_legacy_javascript_is_not_loaded(self) -> None:
        for script in self.parser.scripts:
            self.assertNotIn("jquery", script.lower())
            self.assertNotIn("main.min.js", script)

    def test_internal_anchor_targets_exist(self) -> None:
        internal_targets = {
            href[1:]
            for href in self.parser.hrefs
            if href.startswith("#") and len(href) > 1
        }
        self.assertTrue(internal_targets.issubset(self.parser.ids))
```

Build and run tests. Expected: the test fails while legacy publication images still use `alt="sym"`.

- [ ] **Step 2: Replace generic publication alternatives**

In `_pages/includes/pub.md`, replace every `alt="sym"` value with a concise title-specific description:

- `P-Flow framework overview`
- `Glance diffusion acceleration teaser`
- `FlowInOne multimodal generation teaser`
- `Dream.exe robot manipulation task suite`
- `DoraCycle adaptation cycle overview`
- `EvolveDirector generation and feedback overview`
- `MotionDirector motion customization teaser`
- `Show-1 video generation teaser`
- `Text-to-Parameter character creation teaser`
- `SkyAR sky replacement teaser`
- `Structured Attention model overview`
- `Remote-sensing text-to-image generation examples`
- `E-CEM target detection overview`

- [ ] **Step 3: Add reduced-motion and overflow safeguards**

Append to `_sass/_base.scss`:

```scss
html,
body {
  overflow-x: clip;
}

@media (prefers-reduced-motion: reduce) {
  html {
    scroll-behavior: auto;
  }

  *,
  *::before,
  *::after {
    scroll-behavior: auto !important;
    transition-duration: 0.01ms !important;
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
  }
}
```

- [ ] **Step 4: Add print styles**

Replace `_sass/_print.scss` with:

```scss
@media print {
  .site-header,
  .site-footer,
  .site-nav__menu {
    display: none !important;
  }

  body {
    color: #000;
    background: #fff;
    font-size: 11pt;
  }

  a {
    color: inherit;
  }

  .hero,
  .research,
  .selected-work,
  .content-section,
  .coda {
    break-inside: avoid;
  }
}
```

Add `@import "print";` last in `assets/css/main.scss`.

- [ ] **Step 5: Verify narrow layouts from generated CSS**

Run:

```bash
bundle _2.2.19_ exec jekyll build
python3 -m unittest tests/homepage_structure_test.py -v
rg -n "@media \\(max-width: 44rem\\)|object-position: 31% center|prefers-reduced-motion" _sass
```

Expected: all tests pass and each responsive/accessibility rule is found.

- [ ] **Step 6: Commit responsive and accessibility work**

Run:

```bash
git add -A
parent=$(git rev-parse HEAD)
tree=$(git write-tree)
commit=$(printf '%s\n' 'fix: improve responsive and keyboard behavior' | git commit-tree "$tree" -p "$parent")
git update-ref refs/heads/redesign/homepage-v2 "$commit" "$parent"
git show -s --format=fuller HEAD
```

---

### Task 5: Remove the unused legacy theme

**Files:**
- Modify: `_config.yml`
- Modify: `Gemfile`
- Modify: `Gemfile.lock`
- Modify: `run_server.sh`
- Delete: `_layouts/default.html`
- Delete: `_includes/author-profile.html`
- Delete: `_includes/browser-upgrade.html`
- Delete: `_includes/fetch_google_scholar_stats.html`
- Delete: `_includes/head/custom.html`
- Delete: `_includes/masthead.html`
- Delete: `_includes/scripts.html`
- Delete: `_includes/sidebar.html`
- Delete: `_data/navigation.yml`
- Delete: `_pages/includes/educations.md`
- Delete: `_pages/includes/experience.md`
- Delete: `_pages/includes/homepage.md`
- Delete: `_pages/includes/page_end.md`
- Delete: `_sass/vendor/`
- Delete: `_sass/_archive.scss`
- Delete: `_sass/_animations.scss`
- Delete: `_sass/_buttons.scss`
- Delete: `_sass/_footer.scss`
- Delete: `_sass/_forms.scss`
- Delete: `_sass/_masthead.scss`
- Delete: `_sass/_mixins.scss`
- Delete: `_sass/_navigation.scss`
- Delete: `_sass/_notices.scss`
- Delete: `_sass/_page.scss`
- Delete: `_sass/_reset.scss`
- Delete: `_sass/_sidebar.scss`
- Delete: `_sass/_syntax.scss`
- Delete: `_sass/_tables.scss`
- Delete: `_sass/_utilities.scss`
- Delete: `_sass/_variables.scss`
- Delete: `assets/css/academicons.css`
- Delete: `assets/css/academicons.min.css`
- Delete: `assets/css/collapse.css`
- Delete: `assets/fonts/`
- Delete: `assets/js/`
- Delete after reference confirmation: `images/Beihang_logo.png`
- Delete after reference confirmation: `images/IST_logo.png`
- Delete after reference confirmation: `images/Ritsumeikan_University_logo.png`
- Delete after reference confirmation: `images/fuxi_logo.png`
- Delete after reference confirmation: `images/netease_logo.png`
- Delete after reference confirmation: `images/photo.jpg`
- Delete after reference confirmation: `images/road.png`
- Delete after reference confirmation: `images/RSICC_teaser.png`
- Modify: `tests/homepage_structure_test.py`

**Interfaces:**
- Consumes: the replacement layout, includes, and SCSS from Tasks 1–4.
- Produces: a smaller repository with no unreachable inherited theme or runtime dependencies.

- [ ] **Step 1: Add a legacy-file regression test**

Add:

```python
    def test_legacy_theme_files_are_removed(self) -> None:
        legacy_paths = (
            "_layouts/default.html",
            "_includes/sidebar.html",
            "_includes/masthead.html",
            "_includes/author-profile.html",
            "_data/navigation.yml",
            "assets/js/main.min.js",
            "assets/css/academicons.css",
            "_sass/vendor",
        )
        for relative_path in legacy_paths:
            self.assertFalse((ROOT / relative_path).exists(), relative_path)
```

Run the test before deletion. Expected: it fails and names each remaining legacy path.

- [ ] **Step 2: Confirm the replacement has no legacy references**

Run:

```bash
rg -n "sidebar|masthead|author-profile|greedy-nav|Stickyfill|magnific|academicons|fontawesome|main\\.min\\.js|collapse\\.js" \
  _config.yml _layouts _includes _pages _data assets/css _sass
```

Expected: no replacement file references a legacy component. References inside files scheduled for deletion are acceptable at this point.

- [ ] **Step 3: Delete the listed legacy files**

Delete the exact paths listed in this task. Preserve `_includes/seo.html`, `_includes/analytics.html`, `_includes/head.html`, the new homepage includes, publication assets, favicons, `images/blue_dot.jpg`, and repository workflows.

- [ ] **Step 4: Prune obsolete build configuration**

Replace `Gemfile` with:

```ruby
source "https://rubygems.org"

gem "github-pages", group: :jekyll_plugins
gem "wdm", "~> 0.1.0" if Gem.win_platform?
```

In `_config.yml`:

- Keep only `jekyll-sitemap` and `jekyll-redirect-from` in `plugins` and `whitelist`.
- Remove `compress_html`, `google_scholar_stats_use_cdn`, and excludes for deleted JavaScript source files.
- Keep the existing repository, SEO verification, author, Markdown, Sass, permalink, and timezone settings.

Replace `run_server.sh` with:

```bash
#!/usr/bin/env bash
set -euo pipefail

bundle _2.2.19_ exec jekyll serve --host 127.0.0.1 --port 4001
```

Refresh the lock file:

```bash
bundle _2.2.19_ lock
```

- [ ] **Step 5: Verify there are no broken imports or includes**

Run:

```bash
rg -n "@import|include " assets/css/main.scss _layouts _includes _pages
bundle _2.2.19_ exec jekyll build
python3 -m unittest tests/homepage_structure_test.py -v
```

Expected: imports reference only `tokens`, `base`, `layout`, `home`, `publications`, and `print`; Jekyll exits 0; all tests pass.

- [ ] **Step 6: Commit the cleanup**

Run:

```bash
git add -A
parent=$(git rev-parse HEAD)
tree=$(git write-tree)
commit=$(printf '%s\n' 'chore: remove unused legacy theme files' | git commit-tree "$tree" -p "$parent")
git update-ref refs/heads/redesign/homepage-v2 "$commit" "$parent"
git show -s --format=fuller HEAD
```

---

### Task 6: Final preview and branch backup

**Files:**
- Modify only if verification reveals a specific defect.

**Interfaces:**
- Consumes: the complete redesigned branch.
- Produces: a verified local preview and an up-to-date remote backup branch without changing the live site.

- [ ] **Step 1: Run the complete verification suite**

Run:

```bash
bundle _2.2.19_ exec jekyll clean
bundle _2.2.19_ exec jekyll build --trace
python3 -m unittest tests/homepage_structure_test.py -v
git diff --check
git status --short
```

Expected: the build and tests pass, `git diff --check` is silent, and the working tree is clean.

- [ ] **Step 2: Verify commit metadata**

Run:

```bash
git log origin/master..HEAD --format=fuller
```

Expected: each commit has Rui Zhao's configured author/committer identity, a natural project-focused subject, and no attribution trailers.

- [ ] **Step 3: Start the isolated preview**

Run:

```bash
bundle _2.2.19_ exec jekyll serve --host 127.0.0.1 --port 4001
```

Expected: the redesigned site is available at `http://127.0.0.1:4001/`; the live GitHub Pages site remains unchanged.

- [ ] **Step 4: Review desktop and mobile layouts**

Check:

- Desktop: hero copy sits in the photograph's right-side negative space.
- Tablet: research directions form a clean two-column grid.
- Mobile: the portrait remains visible and hero copy moves below the image.
- Research directions contain no icons or diagrams.
- Publication cards are visually secondary to the Research Agenda.
- Internal navigation stays in the same tab and external profile links open safely.

- [ ] **Step 5: Push only the redesign branch**

Run:

```bash
git push origin redesign/homepage-v2
git status --short --branch
```

Expected: `redesign/homepage-v2` matches its remote branch; `master` and the live site are unchanged.
