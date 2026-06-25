# claude-seo-skills

Three SEO skills for [Claude Code](https://docs.anthropic.com/en/docs/claude-code). Drop them into your skills folder and Claude can optimize titles, audit blog content, and plan SEO strategy on demand.

The skills are niche-agnostic. Examples use interior design as a sample industry, but every rule, formula, and template works with placeholders (`[Topic]`, `[keyword]`, `[brand]`) that adapt to whatever you are building.

## What's inside

| Skill | What it does |
|-------|--------------|
| **heading-master** | H1, meta title, and H2 optimization. Researches SERP competitors, mines People Also Ask questions, applies power-word formulas, and generates high-CTR titles plus featured-snippet-ready H2 structures. Includes a strict 55-60 character validation engine and a 24-title generator. |
| **blog-master** | Full content audit across 8 dimensions (keyword, structure, intent, E-E-A-T, technical, readability, competitive, conversion). Ships with `analyze-blog.py` for automated metrics (keyword density, readability, link/alt-text coverage) and a strategic-improvement engine. |
| **seo-lynx** | End-to-end SEO strategy: GSC analysis, topical-authority clusters, internal-linking architecture, technical SEO, link building, schema markup, and Obsidian canvas strategy maps. Includes a schema reference (`schema-reference.md`) with copy-paste JSON-LD for every common type. |

Each skill is self-contained. It bundles two shared reference files it depends on:

- `seo-semantic-framework.md` - searcher-first thinking, semantic variation, client-centered language
- `seo-character-counting.md` - the exact character-counting standard used for all title and meta limits

## Install

Claude Code loads skills from `~/.claude/skills/` (on Windows: `%USERPROFILE%\.claude\skills\`).

```bash
git clone https://github.com/aibloggs/claude-seo-skills.git
cp -r claude-seo-skills/heading-master ~/.claude/skills/
cp -r claude-seo-skills/blog-master   ~/.claude/skills/
cp -r claude-seo-skills/seo-lynx      ~/.claude/skills/
```

Install all three, or just the ones you want. Each works on its own.

## Use

Once installed, ask Claude in plain language and it will pick the right skill:

- "Optimize the H1 and meta title for this post" - heading-master
- "Audit this blog post for SEO" - blog-master
- "Plan a topical authority cluster for [topic]" - seo-lynx

Or invoke a skill directly with `/heading-master`, `/blog-master`, or `/seo-lynx`.

`blog-master` also runs standalone:

```bash
python blog-master/analyze-blog.py path/to/post.mdx "your primary keyword"
```

## Notes

- Character limits are enforced strictly: meta titles 55-60 chars, meta descriptions 145-160 chars.
- The skills assume a content/blog setup but make no assumptions about your CMS. Markdown and MDX work out of the box.
- The Obsidian canvas section in `seo-lynx` is optional. Skip it if you do not use Obsidian; the canvas JSON is portable to any tool that reads it.

## License

MIT. See [LICENSE](LICENSE).
