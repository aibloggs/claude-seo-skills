---
name: seo-lynx
description: Use when planning SEO strategy, analyzing competitors, building topical authority clusters, creating content maps, analyzing GSC data, planning internal linking, doing link building, generating Obsidian canvas strategy maps, or executing any SEO task. Trigger on SEO, rankings, organic traffic, keywords, SERP, topical authority, competitor research, content strategy, canvas, strategy map, GSC, search console, link building, internal linking, URL structure, schema errors.
---

> **REQUIRED:** Read `./seo-semantic-framework.md` for the foundational SEO thinking approach. Apply searcher-first perspective, semantic variation, and client-centered language to ALL SEO work.

> **REQUIRED:** Read `./seo-character-counting.md` for the professional character counting standard. ALL character counts MUST use this exact method with breakdown verification.

# SEO Lynx - Complete Strategic SEO Engine

## Overview

Comprehensive SEO engine combining strategy, GSC analysis, content planning, technical SEO, and link building. One skill for all SEO execution.

**Core Principle:** Relevance beats authority. 100% relevance on low-authority domain outranks 60% relevance on high-authority domain.

**Core Formula:**
```
Ranking Power = Relevance Score × Authority Score × UX Score
```

**Available Tools:**
| Tool | Capability |
|------|------------|
| **WebSearch** | Find competitors, statistics, SERP data, trends |
| **WebFetch** | Extract content structure from any URL |
| **Python** | Process data, cluster keywords, analyze patterns |
| **Obsidian Canvas** | Visual strategy maps, topical clusters, architecture |
| **Obsidian Notes** | Document research with proper frontmatter |

---

## Self-Annealing Learning System

**This skill evolves through user feedback.** When corrections are made, update this skill immediately.

### Logged Learnings

| Date | Flawed Assumption | Correction | New Rule |
|------|-------------------|------------|----------|
| 2026-01-04 | "Low CTR = bad titles, rewrite them" | Ranking pages should NOT be touched. AI Overview era means lower CTRs are normal. | **Never recommend changing meta titles on pages ranking position 1-10.** |
| 2026-01-04 | "Generic SEO playbook applies" | Must understand business USPs first. | **Always identify business USPs before making recommendations.** |
| 2026-01-04 | "Scatter tactics across many angles" | Business has ONE strategic goal. | **Identify the ONE strategic goal. All recommendations must move toward it.** |

---

## AI Overview Era SEO (2024+)

**The game has changed.** Google's AI Overview answers queries directly in search results.

### New Reality

| Old SEO (pre-2024) | AI Overview Era |
|--------------------|-----------------|
| CTR 5-10% expected for position 5 | CTR 0.5-2% is normal (AI answers query) |
| Clicks = primary success metric | Visibility + brand impressions matter |
| Generic "how to" content wins | Unique data/tools/experiences win |

### What Still Works
- Being the SOURCE that AI Overview cites
- Unique tools (calculators, configurators)
- Interactive experiences (360 VR, quizzes)
- First-party data and case studies
- Brand searches (people search your name)

---

## Business Understanding (CRITICAL)

**NEVER make recommendations without understanding the business first.**

### Before ANY Strategy

Ask or research:
1. What unique tools/features does the business offer?
2. What's the business model? (online-only, local, hybrid)
3. What differentiates them from competitors?
4. What's the conversion path? (booking, calculator, contact)
5. What content already ranks well?

---

# SECTION 1: GSC Analysis

## Regex Patterns Library

### Question Queries (Power Pattern)

```regex
^(what|how|why|when|where|who|does|is|can|will|should|are|do|which|could|would|has|have|did|was|were)
```

**Advanced (includes "best/top"):**
```regex
^(what|how|why|when|where|who|does|is|can|will|should|are|do|which|could|would|has|have|did|was|were|best|top)
```

### Commercial Intent

```regex
(buy|purchase|price|pricing|cost|cheap|best|review|vs|versus|compare|comparison|alternative|discount|deal|shop|order)
```

### Branded Search

```regex
(brandname|brand name|brand-name|brandnme|brandnam)
```
*Include common typos*

### Local SEO

```regex
(near me|in [city]|[city] [service]|[zip code]|local|nearby|close to me)
```

## GSC Analysis Workflows

### Low-Hanging Fruit Identification

```
1. GSC Filter: Position between 11-20
2. Add Filter: Impressions > 100 (last 90 days)
3. Sort by: Position (ascending)
4. Export queries
```

**Priority Matrix:**
| Priority | Criteria |
|----------|----------|
| P1 | Position 11-13 + High impressions |
| P2 | Position 14-16 + Medium impressions |
| P3 | Position 17-20 + Growing impressions |

### Content Decay Detection

```
1. Compare: Last 90 days vs Previous 90 days
2. Filter: Position change > +5 (worse)
3. OR: Clicks decreased > 30%
4. Sort by: Traffic loss (impressions × CTR)
```

**Triage:**
- Category A (Fix immediately): Revenue-critical pages
- Category B (Fix within 30 days): High-traffic info pages
- Category C (Monitor): Low-traffic pages

### Opportunity Mining

```
1. Filter: Clicks = 0
2. Add: Impressions > 50
3. Sort by: Impressions (descending)
```

**Decision Matrix:**
| Situation | Action |
|-----------|--------|
| Existing relevant page | Optimize (add keyword to H2, content) |
| No relevant page + Commercial intent | Create dedicated page |
| Ranking page 1 but no clicks | Optimize title/description |
| Informational + No business value | Skip or low-priority |

## Quick Sheets Formulas

```
CTR: =C2/B2*100
Position change: =D2-E2
Categorize: =IF(D2<=3,"Top 3",IF(D2<=10,"Top 10",IF(D2<=20,"Top 20","Below 20")))
Flag opportunities: =IF(AND(D2>10,D2<21,B2>100),"Opportunity","")
Traffic potential: =B2*0.25
```

---

# SECTION 2: Content Strategy

## The 10x Content Framework

Create content that is 10x better than anything currently ranking:

### Research Phase

1. **SERP Analysis** - Analyze top 10 results for target keyword
2. **Content Audit** - Document what each competitor covers
3. **Gap Identification** - Find missing topics, weak sections
4. **Unique Angle** - Identify your differentiation

### Creation Phase

1. **Comprehensive Outline** - Cover every relevant subtopic
2. **Expert Content** - Original insights, case studies, data
3. **Visual Excellence** - Custom graphics, not stock photos
4. **E-E-A-T Signals** - Author expertise, citations, trust

## Content Tiers

| Tier | Word Count | Purpose | Frequency |
|------|------------|---------|-----------|
| **Pillar** | 3,000-5,000 | Topical authority hub | 1-2/month |
| **Cluster** | 1,500-2,500 | Supporting depth | 4-6/month |
| **FAQ** | 800-1,200 | Long-tail capture | As needed |

## Content Differentiation

| Competitors | Premium Approach |
|-------------|------------------|
| Generic stock photos | Original 3D renders, custom photography |
| Rehashed advice | Real client case studies with data |
| Surface-level tips | Deep technical guides with methodology |
| Keyword-stuffed text | Natural expert voice |
| No author attribution | Full author bio with credentials |

## E-E-A-T Implementation

### Experience Signals
- First-person case studies
- Original project photos
- Specific results with data
- Before/after examples

### Expertise Signals
- Author bio with credentials
- Professional certifications
- Technical depth in content
- Methodology explanations

### Authority Signals
- Backlinks from industry sites
- Mentions in publications
- Expert roundup features
- Brand presence in SERPs

### Trust Signals
- HTTPS + security
- Clear contact information
- Client reviews with names
- Fact-checked citations

## Content Refresh Strategy

### When to Refresh
- Position dropped 5+ places
- Traffic down 30%+
- Content > 6 months old (fast-changing topics)
- Competitor published better content
- New data/research available

### Refresh Checklist
- [ ] Update publication/modified date
- [ ] Add new statistics and data
- [ ] Add recent case studies
- [ ] Remove outdated information
- [ ] Fix all broken links
- [ ] Improve title tag if CTR low
- [ ] Add FAQ schema if missing

---

# SECTION 3: Technical SEO

## URL Structure Rules

| Rule | Do | Don't |
|------|-----|-------|
| Case | `/seo-guide/` | `/SEO-Guide/` |
| Separators | `seo-guide` | `seo_guide` |
| Length | < 60 chars | `/2024/01/15/long-title/` |
| Keywords | `/topic-faq/exact-keyword/` | `/blog/post-12345/` |
| Hierarchy | `/parent-topic/child-topic/` | Flat random slugs |

**The Relevance Multiplier:**
```
Query: "is local SEO dead"

/blog/seo-strategies/      → 40% relevance (generic)
/seo-faq/is-local-seo-dead/ → 100% relevance (exact match)

Impact: 2.5x better ranking potential with same authority
```

## Internal Linking Architecture

### PageRank Flow

```
Authority Passed = (Source Authority × 0.85) / Number of Outbound Links
```

Each link passes ~85% of authority. More links = more dilution.

### Tier Strategy

**Tier 1: Homepage**
- Links to: 5-7 main pages only
- Why limited: Maximize authority per link

**Tier 2: Category Pages**
- Links to: 10-15 pages
- Pattern: Parent → top children → siblings

**Tier 3: Hub Pages**
- Links to: All child pages in cluster
- Pattern: Hub → every FAQ in cluster

**Tier 4: Content Pages**
- Links to: 5-10 pages max
- Pattern: Back to hub + 3-5 related + 1-2 new pages (authority transfer)

### Anchor Text Distribution

| Type | Percentage |
|------|------------|
| Exact match keyword | 30% |
| Partial match (keyword + modifier) | 25% |
| Branded | 20% |
| Generic ("click here") | 15% |
| Related terms | 10% |

### Link Placement Priority

| Location | Weight |
|----------|--------|
| Contextual (within paragraphs) | 100% |
| Navigational (breadcrumbs, menus) | 80% |
| Sidebar/recommended | 50% |
| Footer | 30% |

## Site Architecture Models

### Hub-and-Spoke (Best for Topical Authority)

```
Homepage
├── Topic Hub 1 (SEO)
│   ├── Supporting Pages
│   ├── FAQ Hub
│   │   └── Individual FAQs
│   └── Glossary Hub
├── Topic Hub 2 (PPC)
└── Topic Hub 3 (Content Marketing)
```

**Best for:** B2B SaaS, professional services, niche authorities

## Technical Checklist

### Page-Level
- [ ] Title tag (**55-60 chars** STRICT, keyword at start)
- [ ] Meta description (**155-160 chars** STRICT)
- [ ] H1 tag (one per page, includes keyword)
- [ ] H2-H6 hierarchy (logical, no skipped levels)
- [ ] Image alt text (descriptive)
- [ ] Internal links (3-10 per page)
- [ ] External links (1-3 to authority sites)
- [ ] Schema markup
- [ ] Canonical tag
- [ ] Page speed (< 3 seconds)

### Site-Wide
- [ ] XML sitemap (submitted to GSC)
- [ ] Robots.txt configured
- [ ] HTTPS
- [ ] Core Web Vitals pass:
  - LCP < 2.5s
  - FID < 100ms
  - CLS < 0.1
- [ ] Mobile-first ready
- [ ] Custom 404 page
- [ ] Minimal redirect chains

---

# SECTION 4: Link Building

## Earned Link Building

### Content That Attracts Links

| Type | Potential Links | Why It Works |
|------|-----------------|--------------|
| Original Research (surveys, studies) | 50-200 | Journalists cite data |
| Ultimate Guides (3k-10k words) | 20-100 | Reference material |
| Free Tools/Calculators | 30-150 | Utility value |
| Infographics/Data Viz | 15-75 | Easy to embed |

## Manual Outreach

### Broken Link Building

**Process:**
1. Find broken links on relevant sites (Ahrefs/Screaming Frog)
2. Create replacement content (or use existing)
3. Send outreach email

**Template:**
```
Subject: Broken link on [Page Name]

Hi [Name],

I was reading your article "[Title]" and noticed a broken link
in the [section] section.

The link to [dead site] appears to be down.

I recently published a guide on [topic] that could be a good
replacement: [Your URL]

Either way, thought you'd want to know about the broken link.

Best,
[Your Name]
```

**Conversion rate:** 5-10%

### Resource Page Link Building

**Template:**
```
Subject: Resource suggestion for [Page Name]

Hi [Name],

I noticed your excellent resource page on [topic]. Very helpful!

I recently created [resource type] that covers [subtopic] in depth:
[Your URL]

It includes [unique element], which I haven't seen covered elsewhere.

Would it make sense to add to your list?

Thanks for considering!
[Your Name]
```

**Conversion rate:** 10-20% (if genuinely good fit)

## What to Avoid

### Black Hat (Never Do)

| Tactic | Risk |
|--------|------|
| Buying links | Manual action, deindexing |
| Link exchanges/schemes | Algorithmic penalty |
| Private blog networks (PBNs) | Complete deindexing |
| Automated link building | Guaranteed penalty |

### Gray Hat (Risky)

| Tactic | Assessment |
|--------|------------|
| Niche edits (inserting links) | Can work, carries risk |
| Scholarship link building | Only if genuine |
| Press release sites | Only high quality ones |

## Link Building ROI

**Build links to pages that:**
- Already rank positions 1-10 (defend/improve)
- Show ranking momentum (11-20 moving up)
- Have proven conversion value

**Don't build links to:**
- Unproven content (< 30 days old)
- Pages with no impressions
- Low-value informational content

---

# SECTION 5: Canvas Design System

**CRITICAL:** All canvas maps must be top-tier, professionally designed.

### Base Path

Save canvases and notes wherever you keep your knowledge base. If you use Obsidian, a dated folder structure works well:

`<your-obsidian-vault>/[Year]/[Month]/[DD Month - Topic Name]/`

(Skip this section entirely if you are not using Obsidian; the canvas JSON below is portable.)

**Folder Naming (recommended):**
- Format: `DD Month - Topic Name` (e.g., `11 January - SEO Strategy`)
- Date is when the topic/task was started

### Color Semantics

| Color | Code | Semantic Meaning | Use For |
|-------|------|------------------|---------|
| **Green** | `"4"` | Existing/Complete | Current content, live pages |
| **Red** | `"1"` | Proposed/Action | New content to create |
| **Yellow** | `"3"` | Opportunity/Gap | Content gaps, missing topics |
| **Cyan** | `"6"` | Long-tail/Questions | FAQs, PAA targets |
| **Purple** | `"5"` | Supporting/Related | Cluster content |
| **Orange** | `"2"` | External/Competitor | Competitor pages |

### Arrow Colors

| Arrow Color | Code | Meaning |
|-------------|------|---------|
| **Green** | `"#4CAF50"` | Link exists |
| **Red** | `"#F44336"` | Link needs creation |
| **Orange** | `"#FF9800"` | Priority connection |

### Node Sizing

| Node Type | Width | Height |
|-----------|-------|--------|
| Hub/Pillar | 320 | 100 |
| Cluster Topic | 280 | 80 |
| Supporting Page | 250 | 70 |
| FAQ/Long-tail | 230 | 60 |
| Legend | 200 | 180 |

### Grid Layout

```
Horizontal spacing: 400px between columns
Vertical spacing: 140px between rows
Start position: x=0, y=0 for hub
```

### Topical Authority Canvas Template

```json
{
  "nodes": [
    {"id": "legend", "type": "text", "x": -600, "y": -100, "width": 200, "height": 180, "color": "0", "text": "## Legend\n\n🟢 Existing\n🔴 Proposed\n🟡 Gap\n🔵 FAQ\n🟣 Supporting"},
    {"id": "hub", "type": "text", "x": 0, "y": 0, "width": 320, "height": 100, "color": "4", "text": "# [TOPIC] Hub\n\nPillar page"},
    {"id": "cluster1", "type": "text", "x": -400, "y": 180, "width": 280, "height": 80, "color": "1", "text": "## [Subtopic 1]\n\nSupporting cluster"},
    {"id": "cluster2", "type": "text", "x": 0, "y": 180, "width": 280, "height": 80, "color": "4", "text": "## [Subtopic 2]\n\n✅ Published"},
    {"id": "cluster3", "type": "text", "x": 400, "y": 180, "width": 280, "height": 80, "color": "1", "text": "## [Subtopic 3]\n\nSupporting cluster"}
  ],
  "edges": [
    {"id": "e1", "fromNode": "hub", "toNode": "cluster1", "fromSide": "bottom", "toSide": "top", "color": "#F44336"},
    {"id": "e2", "fromNode": "hub", "toNode": "cluster2", "fromSide": "bottom", "toSide": "top", "color": "#4CAF50"},
    {"id": "e3", "fromNode": "hub", "toNode": "cluster3", "fromSide": "bottom", "toSide": "top", "color": "#F44336"}
  ]
}
```

---

# SECTION 6: Schema & Errors

## Schema Types & When to Use

| Schema | Page Type | Rich Result |
|--------|-----------|-------------|
| BreadcrumbList | Every page (except home) | Breadcrumb trail |
| FAQPage | Pages with Q&A | FAQ accordion |
| Article/BlogPosting | Blog posts | Article card |
| HowTo | Step-by-step guides | How-to steps |
| LocalBusiness | Homepage, contact | Business panel |
| Service | Service pages | Service info |

## Common GSC Schema Errors & Fixes

### Product Schema Errors

| Error | Cause | Fix |
|-------|-------|-----|
| **"offers", "review", or "aggregateRating" required** | Product schema without commercial data | **Remove Product schema** if you're showcasing (not selling) |
| **Missing price** | `offers.price` not specified | Add `offers: { price: "X", priceCurrency: "USD" }` |

**Product Schema Decision Tree:**
```
Are you SELLING this product (price, buy button)?
├── YES → Include full Product schema with offers
└── NO (showcasing/reviewing) → Remove Product schema entirely
```

### Article/BlogPosting Errors

| Error | Cause | Fix |
|-------|-------|-----|
| **Missing author** | No `author` property | Add `author: { "@type": "Person", "name": "..." }` |
| **Missing datePublished** | No publish date | Add `datePublished: "2024-01-15"` (ISO format) |
| **Missing image** | No `image` property | Add article thumbnail/hero image |

---

# SECTION 7: Problem Diagnosis

### Content Not Indexing
```
1. Check robots.txt → Blocking? → Fix
2. Check meta robots → noindex? → Remove
3. GSC URL Inspection → Crawled? → No → Check internal links
4. Sitemap includes URL? → No → Add
5. Orphan page? → Add internal links
6. Thin content? → Expand or consolidate
```

### Rankings Dropped
```
1. Check Google algorithm update → Match timing? → Adapt to update
2. Check GSC manual actions → Present? → Fix and reconsider
3. Check technical issues → Site down? Speed? → Fix
4. Check competitors → They improved? → Improve content
5. Check backlinks → Lost links? → Rebuild
6. Content decay? → Refresh content
```

### High Impressions, No Clicks
```
1. Check title tag → Compelling? → Rewrite with power words
2. Check meta description → Has CTA? → Add benefit + CTA
3. Check SERP position → Below fold? → Improve ranking first
4. Check intent match → Wrong intent? → Adjust content
5. Rich snippets? → Add schema for visibility
```

---

## Quick Reference

### Essential Regex Patterns (GSC)

| Pattern | Purpose |
|---------|---------|
| `^(what\|how\|why\|when\|where\|who\|does\|is\|can)` | Question queries |
| `(buy\|price\|cost\|best\|review\|vs\|compare)` | Commercial intent |
| `(near me\|in [city]\|local\|nearby)` | Local queries |

### Key Formulas

| Metric | Formula |
|--------|---------|
| Topical Authority Score | `(Keywords in top 10 / Total keywords) × 100` |
| Traffic Value | `Sum of (Keyword Volume × CPC)` |
| PageRank Flow | `(Source Authority × 0.85) / Outbound Links` |

### Position Benchmarks

| Position | CTR | Status |
|----------|-----|--------|
| #1 | 25-35% | Money position |
| #2-3 | 10-20% | Money position |
| #4-10 | 5-10% | Top 10 |
| #11-20 | 1-5% | Low-hanging fruit |

---

## Execution Protocol

### Standard Task Flow

1. **Research Phase**
   - WebSearch for top 10 competitors
   - WebFetch to extract their content structure
   - Python to cluster and analyze data

2. **Strategy Phase**
   - Generate Obsidian canvas map (topical authority)
   - Identify content gaps
   - Create content roadmap

3. **Documentation Phase**
   - Save strategy to Obsidian (when requested)
   - Include frontmatter with tags
   - Link related notes with [[wikilinks]]

4. **Execution Phase**
   - Content outlines with schema requirements
   - Internal linking map
   - KPI tracking setup
