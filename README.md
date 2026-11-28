# Ali Hadi | ASHEMERY

Personal website dedicated to digital forensics, incident response, adversary simulation, cybersecurity research, and hands-on education.

**Website:** [www.ashemery.com](https://www.ashemery.com/)

## Explore

| Section | Description |
| --- | --- |
| [Home](https://www.ashemery.com/) | Overview and interactive cybersecurity workbench |
| [Courses](https://www.ashemery.com/courses.html) | Academic courses and educational resources |
| [Research](https://www.ashemery.com/research.html) | Research interests and projects |
| [Publications](https://www.ashemery.com/publications.html) | Papers, books, presentations, and workshops |
| [DFIR Datasets](https://www.ashemery.com/dfir.html) | Public forensic challenges and investigation exercises |
| [Biography](https://www.ashemery.com/bio.html) | Professional, academic, and technical background |
| [Resources](https://www.ashemery.com/misc.html) | Additional resources and website information |
| [Contact](https://www.ashemery.com/contact.html) | Contact information and public GPG key |

## Technical overview

The website is built using HTML5, CSS, and vanilla JavaScript and hosted on GitHub Pages. It requires no backend, build system, external JavaScript framework, or package installation.

Features include responsive layouts, dark/light/system themes, local site-wide search, searchable dataset and publication collections, career timelines, animated binary and particle backgrounds, and an interactive radar and terminal. The radar and terminal are illustrative simulations, not real security monitoring or command-execution tools. Theme and motion preferences are stored locally in the browser where supported.

## Repository structure

```text
assets/          Shared styles, scripts, branding, and search index
docs/            Presentations and supporting documents
files/           Public GPG key and historical stylesheet
images/          Website images and graphics
oldsite/         Archived original website
tools/           Search-index generation utility
*.html           Website pages
ashemery.xml     RSS feed
sitemap.xml      Search engine sitemap
robots.txt       Search engine directives
CNAME            Custom domain configuration
.nojekyll        Static GitHub Pages publishing configuration
```

## Local preview and maintenance

From the repository root, serve the website using Python 3:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Open [http://localhost:8000/](http://localhost:8000/) and press `Ctrl+C` in the terminal to stop the server.

The shared stylesheet is `assets/site.css`, with interactions in `assets/site.js` and preferences in `assets/preferences.js`. When searchable page content changes, regenerate the local search index using:

```bash
python3 tools/reindex.py
```

Commit the generated `assets/search-index.js` together with the relevant page updates. Keep the navigation and sitemap consistent when adding or removing pages. The production website is published from the `main` branch using GitHub Pages.

## Attribution and AI disclosure

The website's design and technical implementation were developed with the assistance of generative AI (ChatGPT), under the direction of the site owner. Research, publications, datasets, and educational contributions remain attributable to their respective authors. See [About this website](https://www.ashemery.com/misc.html#about-this-website) for further information.

The archived original website uses the Basic Noise template by Andreas Viklund; its original attribution is retained in the historical materials.

## Copyright and usage

© 2011–2026 Ali Hadi. Third-party materials remain subject to their respective copyrights and licenses. Publicly shared research and educational materials may be used in accordance with the usage guidance on the website, with appropriate attribution. Please refer to the relevant dataset or publication for any specific terms.

For questions about attribution or use of materials, please visit the [contact page](https://www.ashemery.com/contact.html).
