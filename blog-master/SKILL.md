---
name: blog-master
description: Use when auditing blog posts for SEO quality, analyzing keyword density, identifying content intent, checking E-E-A-T signals, or generating improvement recommendations. Trigger on blog audit, content analysis, keyword density, content score, blog optimization.
---

> **REQUIRED:** Read `./seo-semantic-framework.md` for the foundational SEO thinking approach. Apply searcher-first perspective, semantic variation, and client-centered language to ALL content work.

> **REQUIRED:** Read `./seo-character-counting.md` for the professional character counting standard. ALL character counts MUST use this exact method with breakdown verification.

# Blog Master - Comprehensive Content Audit Engine

## Overview

Deep-dive analysis of blog content across 8 dimensions: keyword optimization, content structure, intent alignment, E-E-A-T signals, technical SEO, readability, competitive positioning, and conversion optimization.

**Core Principle:** Data-driven diagnosis before prescription. Measure first, recommend second.

**Core Formula:**
```
Blog Score = (Keyword × 0.20) + (Structure × 0.15) + (Intent × 0.15) + (E-E-A-T × 0.15) + (Technical × 0.15) + (Readability × 0.10) + (Competitive × 0.05) + (Conversion × 0.05)
```

**Division of Labor:**

| Layer | What It Does | Examples |
|-------|--------------|----------|
| **Python Tool** | Pure calculations & data extraction | Keyword density, word count, Flesch score, link counts |
| **Claude Intelligence** | Strategic analysis & recommendations | Intent identification, E-E-A-T assessment, restructuring, value amplification, competitive positioning |

**Available Tools:**
| Tool | Purpose |
|------|---------|
| **analyze-blog.py** | Automated metrics: density, counts, readability scores |
| **WebSearch** | SERP analysis, PAA mining, competitor discovery |
| **WebFetch** | Extract competitor content for gap analysis |
| **Grep** | Internal linking audit, cannibalization check |
| **Read** | Full content analysis for strategic review |

---

## Intelligence-Driven Analysis

**The Python tool provides DATA. You provide INTELLIGENCE.**

After running `analyze-blog.py`, apply your reasoning to:

### What Python Calculates
- Keyword density percentage
- Word count
- Flesch-Kincaid readability scores
- Heading structure (H1, H2, H3 counts)
- Link counts (internal/external)
- Image alt text coverage
- Paragraph statistics

### What You Analyze (Cannot Be Automated)
- **Search Intent Alignment** - Does content match what Google shows for this query?
- **E-E-A-T Quality** - Are experience signals genuine? Is expertise demonstrated?
- **Competitive Gaps** - What do top 3 competitors cover that we don't?
- **Narrative Flow** - Does the content tell a compelling story?
- **Value Differentiation** - What makes this content 10x better?
- **Conversion Psychology** - Are CTAs placed at psychological trigger points?
- **Restructuring Needs** - Should H2s be reordered for better flow?
- **Content Gaps** - What sections are missing based on PAA and competitors?
- **Snippet Opportunities** - Which H2s can capture featured snippets?
- **AI Overview Potential** - Which sections are most likely to be cited?

---

## The 8 Analysis Dimensions

### 1. Keyword Optimization (20 points)

| Metric | Target | Points |
|--------|--------|--------|
| Primary keyword in title | Yes | 3 |
| Primary keyword in H1 | Yes | 3 |
| Primary keyword in first 100 words | Yes | 3 |
| Primary keyword in at least 1 H2 | Yes | 2 |
| Primary keyword in conclusion | Yes | 2 |
| Keyword density | 1-2% | 4 |
| LSI/semantic keywords present | 5+ | 3 |

**Keyword Density Formula:**
```
Density = (Keyword Occurrences / Total Words) × 100

1.0-2.0% = Optimal
0.5-1.0% = Light (could add more)
2.0-3.0% = Heavy (reduce slightly)
> 3.0% = Over-optimized (risk of penalty)
< 0.5% = Under-optimized (missed opportunity)
```

### 2. Content Structure (15 points)

| Metric | Target | Points |
|--------|--------|--------|
| Single H1 | Exactly 1 | 2 |
| H2s present | 5+ for 2000+ words | 2 |
| Logical heading hierarchy | H1→H2→H3 (no skips) | 2 |
| Answer-first block in intro | 40-60 words, first 200 chars | 3 |
| Paragraphs < 4 sentences | 80%+ | 2 |
| Conclusion with CTA | Present | 2 |
| **User Journey Flow** | Sections in optimal order | 2 |

#### User Journey Flow Analysis (2 points)

Sections must follow the psychological user journey. Audit section order against this framework:

**The User Decision Journey:**
```
AWARENESS → UNDERSTANDING → EVALUATION → DECISION → ACTION
    ↓            ↓              ↓            ↓          ↓
  What?       How?          Cost/Compare   Is it      Start
              Benefits                    for me?
```

**Optimal Section Order by Content Type:**

| Position | Informational Content | Commercial/Service Content |
|----------|----------------------|---------------------------|
| 1 | Definition (What Is X?) | Definition (What Is X?) |
| 2 | Benefits (Why X?) | Benefits (Why X?) |
| 3 | Process (How Does X Work?) | Process (How Does X Work?) |
| 4 | Package/Deliverables | Package/Deliverables |
| 5 | **Cost** (answer early!) | **Cost** (answer early!) |
| 6 | **Timeline** (second most-asked) | **Timeline** (second most-asked) |
| 7 | Comparison (vs alternatives) | Comparison (vs alternatives) |
| 8 | Types/Use Cases | Types/Use Cases |
| 9 | Who Is It For? | Who Is It For? |
| 10 | Success Tips (pre-commit prep) | Success Tips (pre-commit prep) |
| 11 | Concerns/FAQ (objection handling) | Concerns/FAQ (objection handling) |
| 12 | CTA (How to Get Started) | CTA (How to Get Started) |

**Why This Order Works:**

| Section Type | Placement | Psychological Reason |
|--------------|-----------|---------------------|
| Cost/Pricing | Early (pos 5-6) | Users want this answered before investing time reading |
| Timeline | Early (pos 6-7) | Second most common question - respect user time |
| Concerns/FAQ | Late (pos 10-11) | Final objection handling right before CTA |
| Success Tips | Late (pos 9-10) | Prepares committed readers for next steps |
| CTA | Always last | Natural conclusion after all info provided |

**Scoring:**
- 2 points: Cost/Timeline in first half, Concerns near end before CTA
- 1 point: Some sections misplaced but generally logical
- 0 points: Cost buried at end, or Concerns before explaining what the service is

**Red Flags (Automatic Deduction):**
- Cost section in bottom third of article: -2 points
- Concerns/FAQ before Benefits or Process: -1 point
- CTA not at the end: -1 point

### 3. Search Intent Alignment (15 points)

| Intent Type | Indicators | Content Requirements |
|-------------|------------|---------------------|
| **Informational** | what, how, why, guide | Comprehensive answers, no hard sell |
| **Commercial** | best, vs, review, comparison | Honest evaluation, pros/cons |
| **Transactional** | buy, hire, cost, pricing | Clear CTAs, trust signals |
| **Navigational** | brand name, specific product | Direct path to destination |

**Intent Score Calculation:**
| Metric | Target | Points |
|--------|--------|--------|
| Title matches intent | Yes | 4 |
| H2s cover intent expectations | 80%+ | 4 |
| Content depth matches intent | Appropriate | 4 |
| CTA strength matches intent | Aligned | 3 |

### 4. E-E-A-T Signals (15 points)

| Signal | Implementation | Points |
|--------|---------------|--------|
| **Experience** | First-person case studies, original photos, specific results | 4 |
| **Expertise** | Author bio with credentials, technical depth | 4 |
| **Authority** | Outbound citations to authoritative sources | 4 |
| **Trust** | Real data, verifiable claims, transparent disclosure | 3 |

**E-E-A-T Checklist:**
- [ ] Author byline with credentials visible
- [ ] At least 1 first-party data point or case study
- [ ] 2-3 authoritative outbound citations
- [ ] Specific numbers/data (not vague claims)
- [ ] Original visuals (not stock photos)
- [ ] Updated date visible

### 5. Technical SEO (15 points)

| Metric | Target | Points |
|--------|--------|--------|
| Meta title optimized | **55-60 chars** (STRICT), keyword front-loaded | 3 |
| Meta description | **155-160 chars** (STRICT), includes CTA | 3 |
| URL slug | < 60 chars, keyword-focused | 2 |
| Image alt text coverage | 100% of images | 2 |
| Internal links | 5-10 for pillar, 3-5 for cluster | 3 |
| External links | 2-5 authority sources | 2 |

### 6. Readability (10 points)

| Metric | Target | Points |
|--------|--------|--------|
| Flesch Reading Ease | 60-70 (8th grade) | 3 |
| Average sentence length | 15-20 words | 2 |
| Average paragraph length | 3-4 sentences | 2 |
| Transition words | 30%+ of sentences | 2 |
| Active voice | 80%+ | 1 |

**Readability Levels:**
| Flesch Score | Grade Level | Audience |
|--------------|-------------|----------|
| 90-100 | 5th grade | Very easy |
| 80-90 | 6th grade | Easy |
| 70-80 | 7th grade | Fairly easy |
| 60-70 | 8th-9th grade | Standard |
| 50-60 | 10th-12th grade | Fairly difficult |
| 30-50 | College | Difficult |
| 0-30 | Graduate | Very difficult |

### 7. Competitive Positioning (5 points)

| Metric | Target | Points |
|--------|--------|--------|
| Word count vs competitors | Equal or higher | 2 |
| Topic coverage vs competitors | More comprehensive | 2 |
| Unique angle present | Differentiated perspective | 1 |

### 8. Conversion Optimization (5 points)

| Metric | Target | Points |
|--------|--------|--------|
| Clear primary CTA | 1 main action | 2 |
| CTA placement | Above fold + in conclusion | 2 |
| Value proposition visible | Within first 300 words | 1 |

---

## Workflow

```dot
digraph blog_master_workflow {
    rankdir=TB;
    node [shape=box, style=rounded];

    start [label="Start: Receive blog URL/file", shape=ellipse];
    extract [label="Step 1: Extract content\n(Read tool)"];
    analyze [label="Step 2: Run Python analyzer\n(analyze-blog.py)"];
    keyword [label="Step 3: Keyword analysis\n(density, placement, LSI)"];
    structure [label="Step 4: Structure analysis\n(headings, paragraphs)"];
    intent [label="Step 5: Intent identification\n(WebSearch for SERP)"];
    eeat [label="Step 6: E-E-A-T audit\n(signals checklist)"];
    technical [label="Step 7: Technical SEO\n(meta, links, images)"];
    competitive [label="Step 8: Competitive gap\n(WebFetch top 3)"];
    score [label="Step 9: Calculate scores\n(8 dimensions)"];
    recommend [label="Step 10: Generate\nrecommendations"];
    output [label="Output: Full audit report", shape=ellipse];

    start -> extract -> analyze -> keyword -> structure;
    structure -> intent -> eeat -> technical -> competitive;
    competitive -> score -> recommend -> output;
}
```

### Step 1: Extract Content

```bash
Read: [blog file path]
```

Extract:
- Full text content
- Frontmatter metadata
- All headings (H1, H2, H3)
- All links (internal, external)
- All images with alt text

### Step 2: Run Python Analyzer

```bash
python ~/.claude/skills/blog-master/analyze-blog.py [file_path] [primary_keyword]
```

Returns JSON with:
- Word count
- Keyword density
- Keyword placements
- Heading structure
- Paragraph stats
- Readability scores
- Link counts

### Step 3: Keyword Analysis

**Primary Keyword Placement Check:**
```
Location           | Found? | Context
-------------------|--------|--------
Title              | ✅/❌   | [exact match]
H1                 | ✅/❌   | [exact match]
First 100 words    | ✅/❌   | [sentence context]
H2s                | X/Y    | [which H2s]
Conclusion         | ✅/❌   | [sentence context]
```

**LSI/Semantic Keywords:**
Use WebSearch to find related terms:
```
WebSearch: "[primary keyword]" related terms
```

Check presence of top 10-15 related terms in content.

### Step 4: Structure Analysis

**Heading Hierarchy:**
```
H1: [title]
├── H2: [section 1]
│   ├── H3: [subsection]
│   └── H3: [subsection]
├── H2: [section 2]
└── H2: [section 3]
```

Check for:
- Single H1
- No heading level skips
- H2s match search queries (use heading-master criteria)

**Answer-First Block:**
- Must appear in first 200 characters
- 40-60 words (acceptable: 30-90)
- Bold formatting recommended
- Directly answers the H1 question

### Step 5: Intent Identification

```
WebSearch: "[primary keyword]"
```

Analyze SERP:
- What type of content ranks? (guides, listicles, tools)
- What questions appear in PAA?
- What intent do titles suggest?

**Intent Classification:**
| SERP Pattern | Intent Type |
|--------------|-------------|
| "What is", "How to" titles | Informational |
| "Best", "Top 10", "vs" titles | Commercial |
| "Buy", "Price", "Near me" | Transactional |
| Brand names dominate | Navigational |

### Step 6: E-E-A-T Audit

**Experience Signals:**
- [ ] First-person narrative ("We designed...", "I worked with...")
- [ ] Specific project references with details
- [ ] Original photos/renders
- [ ] Quantified results ("saved $3,000", "completed in 2 weeks")

**Expertise Signals:**
- [ ] Author byline present
- [ ] Author credentials stated
- [ ] Technical depth appropriate
- [ ] Industry terminology used correctly

**Authority Signals:**
- [ ] Citations to authoritative sources
- [ ] Statistics from reputable studies
- [ ] Expert quotes (if applicable)

**Trust Signals:**
- [ ] Specific numbers (not "many" or "lots")
- [ ] Verifiable claims
- [ ] Updated date visible
- [ ] Transparency about limitations

### Step 7: Technical SEO Audit

**Meta Analysis:**
```
Title: [title text]
Length: X characters (target: **55-60** STRICT)
Keyword position: Front/Mid/End

Description: [description text]
Length: X characters (target: **155-160** STRICT)
CTA present: ✅/❌
```

**Link Audit:**
```
Internal Links: X (target: 5-10 for pillar)
External Links: X (target: 2-5)
Broken Links: X
```

**Image Audit:**
```
Total Images: X
With Alt Text: X/X (target: 100%)
Missing Alt: [list]
```

### Step 8: Competitive Gap Analysis

```
WebSearch: "[primary keyword]"
WebFetch: Top 3 ranking URLs
```

**Gap Matrix:**
| Topic | Comp 1 | Comp 2 | Comp 3 | You | Gap? |
|-------|--------|--------|--------|-----|------|
| [topic] | ✅/❌ | ✅/❌ | ✅/❌ | ✅/❌ | Yes/No |

**Word Count Comparison:**
| Source | Word Count |
|--------|------------|
| Competitor 1 | X,XXX |
| Competitor 2 | X,XXX |
| Competitor 3 | X,XXX |
| Your Content | X,XXX |

### Step 9: Calculate Scores

Use the scoring rubric to calculate each dimension:

```
Dimension         | Score | Max  | %
------------------|-------|------|-----
Keyword           | X     | 20   | X%
Structure         | X     | 15   | X%
Intent            | X     | 15   | X%
E-E-A-T           | X     | 15   | X%
Technical         | X     | 15   | X%
Readability       | X     | 10   | X%
Competitive       | X     | 5    | X%
Conversion        | X     | 5    | X%
------------------|-------|------|-----
TOTAL             | X     | 100  | X%
```

### Step 10: Generate Recommendations

Prioritize by impact and effort:

| Priority | Issue | Impact | Effort | Recommendation |
|----------|-------|--------|--------|----------------|
| 1 | [issue] | High | Low | [fix] |
| 2 | [issue] | High | Medium | [fix] |
| 3 | [issue] | Medium | Low | [fix] |
| ... | ... | ... | ... | ... |

**Quick Wins (High Impact, Low Effort):**
- Add keyword to title if missing
- Add answer-first block
- Add missing alt text
- Fix heading hierarchy

**Major Improvements (High Impact, High Effort):**
- Rewrite for better intent alignment
- Add missing content sections
- Create original visuals
- Add case studies

---

## Output Format

```markdown
# Blog Audit Report: [Article Title]

**URL/File:** [path]
**Primary Keyword:** [keyword]
**Audit Date:** [date]

---

## Executive Summary

| Dimension | Score | Grade |
|-----------|-------|-------|
| Keyword Optimization | X/20 | A/B/C/D/F |
| Content Structure | X/15 | A/B/C/D/F |
| Intent Alignment | X/15 | A/B/C/D/F |
| E-E-A-T Signals | X/15 | A/B/C/D/F |
| Technical SEO | X/15 | A/B/C/D/F |
| Readability | X/10 | A/B/C/D/F |
| Competitive Position | X/5 | A/B/C/D/F |
| Conversion | X/5 | A/B/C/D/F |
| **TOTAL** | **X/100** | **[Grade]** |

**Overall Assessment:** [1-2 sentence summary]

---

## 1. Keyword Analysis

### Primary Keyword: "[keyword]"

| Metric | Value | Target | Status |
|--------|-------|--------|--------|
| Keyword Density | X.X% | 1-2% | ✅/⚠️/❌ |
| Total Occurrences | X | - | - |
| Word Count | X,XXX | - | - |

### Keyword Placement

| Location | Found | Context |
|----------|-------|---------|
| Title | ✅/❌ | [text] |
| H1 | ✅/❌ | [text] |
| First 100 Words | ✅/❌ | [sentence] |
| H2s | X/Y | [which H2s] |
| Conclusion | ✅/❌ | [sentence] |

### LSI Keywords Coverage

| Keyword | Found | Count |
|---------|-------|-------|
| [lsi term 1] | ✅/❌ | X |
| [lsi term 2] | ✅/❌ | X |
| ... | ... | ... |

**LSI Coverage:** X/15 terms

---

## 2. Content Structure

### Heading Hierarchy

```
H1: [title]
├── H2: [section]
│   └── H3: [subsection]
├── H2: [section]
└── H2: [section]
```

| Check | Status |
|-------|--------|
| Single H1 | ✅/❌ |
| No skipped levels | ✅/❌ |
| H2s match queries | ✅/⚠️/❌ |

### Answer-First Block

| Metric | Value | Target | Status |
|--------|-------|--------|--------|
| Present | ✅/❌ | Yes | - |
| Word Count | X | 40-60 | ✅/⚠️/❌ |
| Position | First X chars | < 200 | ✅/❌ |
| Bold Formatting | ✅/❌ | Yes | - |

### Paragraph Analysis

| Metric | Value | Target | Status |
|--------|-------|--------|--------|
| Total Paragraphs | X | - | - |
| Avg Sentences/Para | X.X | 3-4 | ✅/⚠️/❌ |
| % Under 4 Sentences | X% | 80%+ | ✅/⚠️/❌ |

### User Journey Flow Analysis

**Current Section Order:**
| # | Section | Category | Optimal Position | Status |
|---|---------|----------|------------------|--------|
| 1 | [H2 Title] | Definition | 1 | ✅ |
| 2 | [H2 Title] | Benefits | 2 | ✅ |
| ... | ... | ... | ... | ... |
| X | Cost | Cost | 5-6 | ✅/❌ |
| X | Concerns | Objections | 10-11 | ✅/❌ |

**Flow Assessment:**
| Check | Status | Impact |
|-------|--------|--------|
| Cost/Pricing in first half | ✅/❌ | Users want this early |
| Timeline in first half | ✅/❌ | Second most-asked question |
| Concerns near CTA | ✅/❌ | Final objection handling |
| CTA at end | ✅/❌ | Natural conclusion |

**Flow Score:** X/2 points

**Recommended Reorder (if needed):**
| Current Position | Section | Move To | Why |
|------------------|---------|---------|-----|
| X | [Section] | Y | [Reason] |

---

## 3. Search Intent Analysis

### Detected Intent: [Informational/Commercial/Transactional/Navigational]

**SERP Analysis:**
| Position | Title | Intent Signal |
|----------|-------|---------------|
| 1 | [title] | [intent] |
| 2 | [title] | [intent] |
| 3 | [title] | [intent] |

**PAA Questions Found:**
1. [question]
2. [question]
3. [question]

### Intent Alignment Score

| Check | Status | Notes |
|-------|--------|-------|
| Title matches SERP intent | ✅/❌ | |
| Content depth appropriate | ✅/❌ | |
| CTA strength aligned | ✅/❌ | |
| H2s cover PAA topics | ✅/⚠️/❌ | X/Y covered |

---

## 4. E-E-A-T Analysis

### Experience Signals

| Signal | Present | Evidence |
|--------|---------|----------|
| First-person narrative | ✅/❌ | [quote if found] |
| Specific project reference | ✅/❌ | [reference] |
| Original visuals | ✅/❌ | [count] |
| Quantified results | ✅/❌ | [data point] |

### Expertise Signals

| Signal | Present | Details |
|--------|---------|---------|
| Author byline | ✅/❌ | [name] |
| Credentials stated | ✅/❌ | [credentials] |
| Technical depth | ✅/⚠️/❌ | [assessment] |

### Authority Signals

| Signal | Present | Details |
|--------|---------|---------|
| Authoritative citations | ✅/❌ | X sources |
| Statistics with sources | ✅/❌ | X data points |

### Trust Signals

| Signal | Present |
|--------|---------|
| Specific numbers | ✅/❌ |
| Updated date | ✅/❌ |
| Transparent limitations | ✅/❌ |

---

## 5. Technical SEO

### Meta Tags

| Element | Current | Assessment |
|---------|---------|------------|
| Title | "[title]" | X chars - ✅/⚠️/❌ |
| Description | "[desc]" | X chars - ✅/⚠️/❌ |
| URL | [url] | X chars - ✅/⚠️/❌ |

### Links

| Type | Count | Target | Status |
|------|-------|--------|--------|
| Internal | X | 5-10 | ✅/⚠️/❌ |
| External | X | 2-5 | ✅/⚠️/❌ |
| Broken | X | 0 | ✅/❌ |

### Images

| Metric | Value | Status |
|--------|-------|--------|
| Total Images | X | - |
| With Alt Text | X/X | ✅/⚠️/❌ |
| Missing Alt | [list] | - |

---

## 6. Readability Analysis

| Metric | Value | Target | Status |
|--------|-------|--------|--------|
| Flesch Reading Ease | X | 60-70 | ✅/⚠️/❌ |
| Grade Level | X | 8th-9th | ✅/⚠️/❌ |
| Avg Sentence Length | X words | 15-20 | ✅/⚠️/❌ |
| Avg Paragraph Length | X sentences | 3-4 | ✅/⚠️/❌ |

---

## 7. Competitive Analysis

### Word Count Comparison

| Source | Words | vs You |
|--------|-------|--------|
| Competitor 1 | X,XXX | +/-X% |
| Competitor 2 | X,XXX | +/-X% |
| Competitor 3 | X,XXX | +/-X% |
| **Your Content** | **X,XXX** | - |

### Content Gap Matrix

| Topic | C1 | C2 | C3 | You | Gap? |
|-------|----|----|----|----|------|
| [topic] | ✅ | ✅ | ✅ | ❌ | **YES** |
| [topic] | ✅ | ✅ | ❌ | ✅ | No |

### Gaps to Address

1. **[Gap Topic]** - All 3 competitors cover, you don't
2. **[Gap Topic]** - 2/3 competitors cover

---

## 8. Conversion Analysis

| Element | Present | Location |
|---------|---------|----------|
| Primary CTA | ✅/❌ | [location] |
| Above-fold CTA | ✅/❌ | - |
| Conclusion CTA | ✅/❌ | - |
| Value proposition | ✅/❌ | First X words |

---

## Prioritized Recommendations

### Quick Wins (Do Immediately)

| # | Issue | Fix | Impact |
|---|-------|-----|--------|
| 1 | [issue] | [specific fix] | +X points |
| 2 | [issue] | [specific fix] | +X points |

### Medium Effort

| # | Issue | Fix | Impact |
|---|-------|-----|--------|
| 1 | [issue] | [specific fix] | +X points |

### Major Improvements

| # | Issue | Fix | Impact |
|---|-------|-----|--------|
| 1 | [issue] | [specific fix] | +X points |

---

## Projected Score After Fixes

| Dimension | Current | Projected | Change |
|-----------|---------|-----------|--------|
| Keyword | X/20 | X/20 | +X |
| Structure | X/15 | X/15 | +X |
| ... | ... | ... | ... |
| **TOTAL** | **X/100** | **X/100** | **+X** |

**Projected Grade:** [Grade]
```

---

## Grading Scale

| Score | Grade | Assessment |
|-------|-------|------------|
| 90-100 | A | Excellent - Minor tweaks only |
| 80-89 | B | Good - Few improvements needed |
| 70-79 | C | Average - Moderate improvements needed |
| 60-69 | D | Below Average - Significant work needed |
| < 60 | F | Poor - Major rewrite recommended |

---

## Integration with Other Skills

| Skill | When to Use |
|-------|-------------|
| `heading-master` | Optimize H1/title and fix H2 structure after the audit flags issues |
| `seo-lynx` | Major content rewrites or full SEO strategy overhaul |

---

## Quick Reference

### Minimum Passing Criteria

| Metric | Minimum |
|--------|---------|
| Keyword density | 0.8% |
| Answer-first block | Present |
| H1 count | Exactly 1 |
| Internal links | 3+ |
| External links | 2+ |
| Alt text coverage | 80%+ |
| E-E-A-T signals | 2+ categories |

### Red Flags (Automatic Grade Reduction)

| Issue | Penalty |
|-------|---------|
| Multiple H1s | -10 points |
| Zero internal links | -10 points |
| Keyword density > 3% | -5 points |
| No author attribution | -5 points |
| No answer-first block | -5 points |
| Broken links present | -3 points each |

### Content Length Guidelines

| Content Type | Target Words | Min H2s |
|--------------|--------------|---------|
| FAQ/Quick Answer | 800-1,200 | 3-4 |
| Standard Article | 1,500-2,000 | 5-7 |
| Comprehensive Guide | 2,500-3,500 | 7-10 |
| Ultimate Pillar | 3,500-5,000 | 10-15 |

---

## Advanced Suggestions Engine

After diagnosis, generate strategic improvements across 7 categories. Each suggestion includes implementation difficulty, impact score, and specific tactics.

```dot
digraph suggestions_engine {
    rankdir=LR;
    node [shape=box, style=rounded];

    audit [label="Audit\nComplete", shape=ellipse];
    restructure [label="1. Restructure\nContent Flow"];
    amplify [label="2. Amplify\nValue"];
    snippet [label="3. Dominate\nSnippets"];
    ai [label="4. Optimize for\nAI Overview"];
    semantic [label="5. Enrich\nSemantics"];
    convert [label="6. Maximize\nConversions"];
    fresh [label="7. Signal\nFreshness"];

    audit -> restructure;
    audit -> amplify;
    audit -> snippet;
    audit -> ai;
    audit -> semantic;
    audit -> convert;
    audit -> fresh;
}
```

---

## 1. Content Restructuring Strategies

### The Narrative Arc Audit

Every blog should follow a psychological journey:

```
AWARENESS → UNDERSTANDING → EVALUATION → DECISION → ACTION
    ↓            ↓              ↓            ↓          ↓
  What?       How?          Compare      Is it       Start
                                        for me?
```

**Restructuring Triggers:**

| Symptom | Diagnosis | Restructure Action |
|---------|-----------|-------------------|
| High bounce rate | Answer buried | Move answer-first block to top |
| Low time on page | Poor flow | Reorder H2s by intent stage |
| Drop-off at middle | Wall of text | Break into subsections with H3s |
| Low scroll depth | Front-loaded content | Add compelling hooks throughout |
| High exit at CTA | CTA feels abrupt | Add transition section before CTA |

### H2 Reordering Matrix

**Optimal H2 Sequence by Content Type:**

| Position | Informational | Commercial | Transactional |
|----------|---------------|------------|---------------|
| 1 | What Is X? | Quick Answer/Verdict | Cost/Pricing Overview |
| 2 | How Does X Work? | Comparison Table | What's Included |
| 3 | Benefits/Why X | Winner by Category | Process/Timeline |
| 4 | Types/Examples | Pros & Cons | Who It's For |
| 5 | Common Mistakes | Who Each Is For | How to Get Started |
| 6 | Who Is X For? | Our Recommendation | FAQ |
| 7 | How to Get Started | FAQ | CTA Section |

### Section Surgery Tactics

**Break Up Long Sections:**
```
BEFORE: One 800-word H2 section
AFTER:
  H2: Main Topic (200 words intro)
    H3: Subtopic A (200 words)
    H3: Subtopic B (200 words)
    H3: Subtopic C (200 words)
```

**Merge Thin Sections:**
```
BEFORE:
  H2: Topic A (100 words)
  H2: Topic B (100 words)
  H2: Topic C (100 words)
AFTER:
  H2: Topics A, B & C Explained (300 words, structured list)
```

**Add Transition Hooks:**
```markdown
## How Does X Work?

[Content about the process...]

**Now that you understand the process, you're probably wondering about cost.**

## How Much Does X Cost?
```

### Content Block Optimization

| Block Type | When to Add | Implementation |
|------------|-------------|----------------|
| **Comparison Table** | Evaluative content | Add at top for quick scanning |
| **Step-by-Step List** | Process content | Numbered, with time estimates |
| **Pro/Con Box** | Decision content | Visual callout with icons |
| **Quick Answer Box** | Informational | Bold, above the fold, 40-60 words |
| **Cost Calculator** | Pricing content | Interactive or static range table |
| **Before/After** | Transformation content | Visual side-by-side |

---

## 2. Value Amplification Strategies

### The 10x Content Checklist

Transform average content into exceptional content:

| Dimension | Average (1x) | Good (3x) | Exceptional (10x) |
|-----------|--------------|-----------|-------------------|
| **Data** | Generic claims | Industry stats | Original research/case study |
| **Visuals** | Stock photos | Custom graphics | Interactive elements |
| **Depth** | Surface overview | Detailed guide | Expert masterclass |
| **Examples** | Hypothetical | 1-2 real examples | 5+ detailed case studies |
| **Proof** | Claims only | Some citations | Expert quotes + data |
| **Utility** | Information | Actionable tips | Templates/tools/calculators |
| **Perspective** | Common knowledge | Unique insights | Contrarian/insider view |

### First-Party Data Injection

**Types of Original Data to Add:**

| Data Type | Example | Impact |
|-----------|---------|--------|
| Project data | "Across [X]+ projects, we found..." | Very High |
| Survey results | "We surveyed 500 homeowners..." | Very High |
| A/B test results | "Testing showed 40% prefer..." | High |
| Before/after metrics | "Clients save an average of $3,200" | High |
| Process documentation | "Our 7-step method includes..." | Medium |
| Tool comparisons | "We tested 15 tools..." | Medium |

**Implementation:**
```markdown
## How Much Does Interior Design Cost?

**Based on our analysis of [N] completed projects:**

| Room Type | Average Cost | Range |
|-----------|-------------|-------|
| Living Room | $847 | $450-$1,500 |
| Bedroom | $623 | $350-$1,100 |
| Kitchen | $1,247 | $800-$2,000 |

*Replace with figures from your own project database*
```

### Expert Credibility Boosters

| Tactic | Implementation | Effort |
|--------|----------------|--------|
| Author credentials | Add "X years experience, Y projects" | Low |
| Methodology disclosure | "How we evaluate..." section | Medium |
| Limitation transparency | "This doesn't work for..." | Low |
| Update log | "Last updated: [date], added [section]" | Low |
| Expert review badge | "Reviewed by [credential]" | Medium |
| Citation enhancement | Link to studies, not just claims | Medium |

### Interactive Element Opportunities

| Element | Best For | Complexity |
|---------|----------|------------|
| **Cost Calculator** | Pricing pages | High |
| **Quiz/Assessment** | "Is X right for you?" | Medium |
| **Comparison Tool** | Product comparisons | High |
| **Checklist Download** | How-to guides | Low |
| **Room Visualizer** | Design content | Very High |
| **Progress Tracker** | Multi-step processes | Medium |
| **360° Gallery** | Portfolio/showcase | Medium |

---

## 3. Featured Snippet Domination

### Snippet Types & Triggers

| Snippet Type | Trigger Query | Content Format |
|--------------|---------------|----------------|
| **Paragraph** | "What is...", "Why does..." | 40-60 word definition |
| **List (ordered)** | "How to...", "Steps to..." | Numbered H3s or list |
| **List (unordered)** | "Types of...", "Best..." | Bulleted list 4-8 items |
| **Table** | "X vs Y", "...cost", "...comparison" | 3+ column table |

### Paragraph Snippet Formula

```markdown
## What Is [Topic]?

**[Topic] is** [40-60 word definition that directly answers the query,
starting with the keyword, self-contained without needing context,
ending with a clear benefit or differentiator].

[Additional context in following paragraphs...]
```

**Example:**
```markdown
## What Is Online Interior Design?

**Online interior design is** a professional design service delivered entirely
through digital communication, where designers create custom room plans, 3D
renderings, and shopping lists without ever visiting your home. It typically
costs 60-80% less than traditional in-person design services while delivering
the same professional results.
```

### List Snippet Formula

```markdown
## How to [Action]

**To [action], follow these [X] steps:**

1. **[Step 1 Name]** - Brief description (10-15 words)
2. **[Step 2 Name]** - Brief description
3. **[Step 3 Name]** - Brief description
4. **[Step 4 Name]** - Brief description
5. **[Step 5 Name]** - Brief description

[Detailed explanations below...]
```

### Table Snippet Formula

```markdown
## [Topic A] vs [Topic B]

| Feature | [Topic A] | [Topic B] |
|---------|-----------|-----------|
| Cost | $X-$Y | $Z-$W |
| Timeline | X weeks | Y weeks |
| Best For | [Use case] | [Use case] |
| Pros | [Key benefit] | [Key benefit] |
| Cons | [Key drawback] | [Key drawback] |

[Detailed comparison below...]
```

### Snippet Audit Checklist

For each target query:

- [ ] H2 contains exact query or close variant
- [ ] Answer appears immediately after H2 (within 50 words)
- [ ] Answer is self-contained (doesn't need surrounding context)
- [ ] Answer matches the format Google shows for this query
- [ ] Answer is 40-60 words for paragraph, 4-8 items for list
- [ ] No competitor currently owns this snippet (or theirs is weak)

---

## 4. AI Overview Optimization

### What Gets Cited in AI Overviews

| Content Type | Citation Likelihood | How to Optimize |
|--------------|---------------------|-----------------|
| Direct definitions | Very High | Start with "X is..." |
| Numbered steps | Very High | Use H3s for each step |
| Comparison tables | High | Include clear differentiators |
| Cost/pricing data | High | Specific ranges, not vague |
| Expert statements | Medium | Attribute to named author |
| Statistics | High | Include source |

### AI Overview Content Format

```markdown
## [Question as H2]

**[Direct answer in first sentence, starting with the keyword].**

[Second sentence adding context or a key qualifier.]

[Third sentence with a specific data point or example.]

[Optional: Additional context below...]
```

### Entity Optimization for AI

**Include clear entity markers:**

```markdown
**Online interior design** is a service category where...

Unlike **traditional interior design**, which requires...

Popular platforms include **Havenly**, **Decorilla**, and **Modsy**...

According to the **American Society of Interior Designers (ASID)**...
```

### AI Overview Targets Per Article

Identify 2-3 H2s most likely to be cited:

| Priority | H2 Type | Why |
|----------|---------|-----|
| 1 | Definitional (What Is X?) | Most commonly cited |
| 2 | Cost/Pricing (How Much?) | Specific data is valuable |
| 3 | Comparison (X vs Y) | Decision-making context |
| 4 | Process (How Does X Work?) | Procedural knowledge |

---

## 5. Semantic Enrichment

### Entity Coverage Audit

Every topic has key entities (people, places, things, concepts) that Google expects to see.

**Extract entities with:**
```
WebSearch: "[primary keyword]" → Analyze top 3 results
Look for: Brand names, product names, industry terms, expert names,
          organizations, locations, methodologies, tools
```

**Entity Coverage Matrix:**

| Entity Type | Expected Entities | In Your Content? | Action |
|-------------|-------------------|------------------|--------|
| Brands | Havenly, Decorilla, Modsy | ✅/❌ | Add comparison |
| Concepts | E-design, virtual design | ✅/❌ | Define in content |
| Processes | Mood board, 3D rendering | ✅/❌ | Explain each |
| Credentials | ASID, NCIDQ | ✅/❌ | Mention relevance |

### LSI Keyword Integration

**Find LSI keywords:**
```
WebSearch: "[primary keyword]"
Extract: Related searches, PAA questions, Competitor H2s
```

**Integration methods:**

| Method | Example | Best For |
|--------|---------|----------|
| H2 heading | "Virtual Interior Design vs E-Design" | Direct targeting |
| H3 subheading | "Common Online Design Misconceptions" | Supporting content |
| FAQ schema | "Is e-design worth it?" | Long-tail capture |
| Natural paragraph | "Unlike traditional in-person design..." | Semantic depth |

### Topic Depth Scoring

| Depth Level | Indicators | Score |
|-------------|------------|-------|
| Surface | Only covers main keyword | 1 |
| Basic | Covers 5-10 related terms | 2 |
| Good | Covers 15-20 related terms | 3 |
| Comprehensive | Covers 25+ related terms | 4 |
| Authoritative | Covers all major entities + unique insights | 5 |

**Target: Level 4-5 for pillar content, Level 3+ for cluster content**

---

## 6. Conversion Optimization Deep Dive

### CTA Placement Strategy

| Location | Type | When to Use |
|----------|------|-------------|
| **Above fold** | Soft CTA | Always (for ready buyers) |
| **After pain point** | Problem-aware CTA | When problem is clear |
| **After value proposition** | Solution CTA | After explaining benefits |
| **Mid-content** | Contextual CTA | At natural break points |
| **After comparison** | Decision CTA | When alternative is discussed |
| **Conclusion** | Primary CTA | Always |
| **Sticky/Float** | Persistent CTA | Long-form content only |

### CTA Copy Optimization

| Weak CTA | Strong CTA | Why Better |
|----------|------------|------------|
| "Contact Us" | "Get Your Free Design Quote" | Specific value |
| "Learn More" | "See How It Works (2 min)" | Time commitment |
| "Submit" | "Show Me My Room Design" | Outcome-focused |
| "Book Now" | "Book Your Free 30-Min Consultation" | Specificity |
| "Get Started" | "Start Your Room Transformation" | Emotional outcome |

### Conversion Trigger Points

Identify moments in content where reader is most ready to convert:

| Content Signal | Reader State | CTA Trigger |
|----------------|--------------|-------------|
| Finished reading "how it works" | Understanding | "Ready to try it?" |
| Saw pricing section | Evaluating | "Get exact quote for your room" |
| Read comparison | Deciding | "See why clients choose us" |
| Saw case study | Believing | "Get similar results" |
| Finished FAQ | Objections resolved | "No more questions? Let's start" |

### Value Proposition Checklist

Within first 300 words, content should communicate:

- [ ] **What** you offer (service/product)
- [ ] **Who** it's for (ideal customer)
- [ ] **Why** it's better (differentiator)
- [ ] **Proof** it works (social proof/results)
- [ ] **How** to get it (clear next step)

---

## 7. Content Freshness Signals

### Freshness Indicators to Add

| Signal | Implementation | SEO Impact |
|--------|----------------|------------|
| **Updated date** | "Last updated: January 2026" | High |
| **Year in title** | "2026 Guide to..." | Medium |
| **Recent stats** | Statistics from last 12 months | High |
| **Current events** | Reference recent industry changes | Medium |
| **Version history** | "v2.0 - Added X section" | Low |
| **Changelog section** | Bottom of article | Medium |

### Content Decay Triggers

Flag for refresh when:

| Metric | Threshold | Action |
|--------|-----------|--------|
| Position drop | -5 or more | Investigate + refresh |
| Traffic drop | -30% MoM | Content audit |
| CTR drop | -20% | Title/description refresh |
| Last update | >6 months | Add new section |
| Competitor surge | New #1 ranking | Gap analysis |

### Evergreen Refresh Strategy

**Quarterly Review Checklist:**

- [ ] Update year references (if any)
- [ ] Check for broken links
- [ ] Add any new relevant statistics
- [ ] Update pricing/cost ranges
- [ ] Add new case study or example
- [ ] Verify all claims are still accurate
- [ ] Check competitor content for new sections
- [ ] Update modified date in frontmatter

---

## Suggestion Priority Matrix

After analysis, categorize all suggestions:

| Priority | Criteria | Timeline |
|----------|----------|----------|
| 🔴 **Critical** | Score impact >10 points, Easy to implement | This session |
| 🟠 **High** | Score impact 5-10 points | This week |
| 🟡 **Medium** | Score impact 2-5 points | This month |
| 🟢 **Low** | Score impact <2 points, Nice to have | When convenient |

### Implementation Order

```
1. Answer-first block (if missing) → +5-8 points
2. Keyword placement fixes → +3-5 points
3. Missing H2 sections (gaps) → +3-5 points
4. E-E-A-T signal additions → +3-5 points
5. Snippet optimization → +2-3 points
6. Internal linking → +2-3 points
7. CTA optimization → +1-2 points
8. Semantic enrichment → +1-2 points
```

---

## Suggestion Output Template

```markdown
## Strategic Improvement Plan: [Article Title]

**Current Score:** X/100 ([Grade])
**Projected Score:** X/100 ([Grade])
**Priority Actions:** X critical, X high, X medium

---

### 🔴 Critical (Do Immediately)

#### 1. [Issue Name]
**Problem:** [What's wrong]
**Impact:** +X points
**Fix:** [Specific implementation steps]

**Before:**
[Current state]

**After:**
[Target state with example]

---

### 🟠 High Priority (This Week)

#### 2. [Issue Name]
[Same format...]

---

### 🟡 Medium Priority (This Month)

#### 3. [Issue Name]
[Same format...]

---

### 🟢 Low Priority (When Convenient)

#### 4. [Issue Name]
[Same format...]

---

### Content Restructuring Recommendation

**Current Flow:**
1. [H2] - [Assessment]
2. [H2] - [Assessment]
...

**Recommended Flow:**
1. [H2] - [Why this order]
2. [H2] - [Why this order]
...

---

### Value Amplification Opportunities

| Opportunity | Current | Target | Effort |
|-------------|---------|--------|--------|
| First-party data | None | 2+ data points | Medium |
| Case studies | 0 | 2-3 examples | High |
| Comparison table | None | Add vs competitor | Low |
| Interactive element | None | Cost calculator | High |

---

### Snippet Capture Targets

| Query | Current Owner | Your H2 | Action Needed |
|-------|---------------|---------|---------------|
| [query] | [competitor] | [your H2] | [specific fix] |

---

### Implementation Checklist

- [ ] Add answer-first block (40-60 words, bold)
- [ ] Add keyword to [location]
- [ ] Add [missing section]
- [ ] Add [E-E-A-T signal]
- [ ] Restructure [section]
- [ ] Add [X] internal links
- [ ] Optimize [H2] for snippet
- [ ] Update modified date
```
