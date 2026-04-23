# Academic Pages

A [Copier](https://copier.readthedocs.io/) template for personal academic homepages.

Generates a complete academic website with:
- Homepage with bio, photo, and social links
- Research experience, publications, activities, education, dissemination pages
- LaTeX CV generator (Research Council of Finland format)
- LaTeX publication list generator (RCF categories)
- GitHub Actions deployment to GitHub Pages
- Test suite

Built with [ProperDocs](https://github.com/ProperDocs/properdocs) + [MaterialX](https://github.com/jaywhj/mkdocs-materialx). All content driven by YAML data files.

## Usage

### Generate a new site

```bash
pip install copier
copier copy gh:TEMPLATE_OWNER/academic-pages my-site
cd my-site
```

Answer the prompts (name, ORCID, institution, GitHub username, etc.).

### Preview locally

```bash
uv sync
uv run properdocs serve
```

### Customize

1. Edit `data/personal.yaml` — your bio, photo, tagline, social links
2. Edit `data/publications.yaml`, `data/research.yaml`, etc. — your academic content
3. Add your photo to `website/assets/photo.jpg`
4. Push to deploy via GitHub Actions

### Update from template

When the template is updated with new features or fixes:

```bash
copier update
```

Copier merges template changes with your project, preserving your data files.

## License

MIT
