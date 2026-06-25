# SEO Character Counting Standard

**REQUIRED: All SEO tools MUST use this standard for character counting.**

## The Rule

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ALWAYS count characters using the exact method below.                  │
│  ALWAYS show the count breakdown to the user.                          │
│  NEVER estimate or approximate character counts.                        │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Character Limits Reference

| Element | Optimal | Maximum | Display Limit |
|---------|---------|---------|---------------|
| **Title Tag** | 55-60 | 60 | ~60 chars (Google SERP) |
| **H1** | 50-70 | 70 | No limit (on-page) |
| **Meta Description** | 150-155 | 160 | ~155-160 chars |
| **URL Slug** | 50-60 | 75 | Full display |
| **Alt Text** | 80-100 | 125 | Screen readers |
| **OG Title** | 55-60 | 60 | Social cards |
| **OG Description** | 55-60 | 65 | Social cards |

---

## Counting Method (MANDATORY)

### Step 1: Use JavaScript-Style Character Count

Every character = 1, including:
- Letters (a-z, A-Z)
- Numbers (0-9)
- Spaces ( )
- Punctuation (: , . ! ? ' " -)
- Special characters (° © ® ™ & @ # $ % etc.)

```
Example: "Hello World" = 11 characters (including space)
```

### Step 2: Show Breakdown Format

**ALWAYS display counts in this format:**

```
Title: "Online Living Room Design: See Your Space in 360° First"

Character Breakdown:
├── "Online Living Room Design:" = 26 chars
├── " " (space) = 1 char
├── "See Your Space in 360°" = 22 chars
├── " " (space) = 1 char
├── "First" = 5 chars
└── TOTAL: 55 characters ✅ (target: 55-60)
```

### Step 3: Segment Counting for Accuracy

Break long strings into segments of ~10-15 characters:

```
"Online Living Room Design: See Your Space in 360° First"

Segments:
[Online Livi] = 11
[ng Room Des] = 11
[ign: See Yo] = 11
[ur Space in] = 11
[ 360° First] = 11

Total: 55 characters
```

### Step 4: Verification Formula

```
Word count method (cross-check):
- Count each word's letters
- Add 1 for each space between words
- Add 1 for each punctuation mark

"Online Living Room Design: See Your Space in 360° First"
Online(6) + space(1) + Living(6) + space(1) + Room(4) + space(1) +
Design(6) + colon(1) + space(1) + See(3) + space(1) + Your(4) +
space(1) + Space(5) + space(1) + in(2) + space(1) + 360(3) +
degree(1) + space(1) + First(5) = 55 ✓
```

---

## Special Characters Reference

| Character | Name | Counts As |
|-----------|------|-----------|
| ° | Degree symbol | 1 character |
| — | Em dash | 1 character |
| – | En dash | 1 character |
| ' | Smart apostrophe | 1 character |
| " " | Smart quotes | 1 character each |
| & | Ampersand | 1 character |
| © | Copyright | 1 character |
| ® | Registered | 1 character |
| ™ | Trademark | 1 character |
| … | Ellipsis | 1 character |
| € £ ¥ | Currency | 1 character each |

**Note:** HTML entities (&amp;, &copy;) render as single characters in browser.

---

## Output Format for All SEO Audits

When reporting character counts, use this template:

```markdown
### Character Analysis

**Text:** "[exact text being analyzed]"

| Metric | Value | Target | Status |
|--------|-------|--------|--------|
| Characters | XX | 55-60 | ✅/⚠️/❌ |
| Words | XX | 6-12 | ✅/⚠️/❌ |

**Breakdown:**
- Segment 1: "[text]" = XX chars
- Segment 2: "[text]" = XX chars
- Total: XX characters

**Verification:** [word-by-word count showing math]
```

---

## Status Indicators

| Status | Meaning | Action |
|--------|---------|--------|
| ✅ | Within optimal range | Good to use |
| ⚠️ | Near limit (within 5 chars) | Consider shortening |
| ❌ | Over limit | Must shorten |

### Title Tag Status

| Count | Status | Notes |
|-------|--------|-------|
| 1-50 | ⚠️ | Could be longer, missing opportunity |
| 51-60 | ✅ | Optimal range |
| 61-65 | ⚠️ | May truncate on mobile |
| 66+ | ❌ | Will truncate, must shorten |

### Meta Description Status

| Count | Status | Notes |
|-------|--------|-------|
| 1-120 | ⚠️ | Too short, expand |
| 121-155 | ✅ | Optimal range |
| 156-160 | ⚠️ | Near limit |
| 161+ | ❌ | Will truncate |

---

## Quick Count Commands

For fast verification, use these mental math tricks:

### 10-Character Blocks

```
"abcdefghij" = 10 characters exactly

Count how many 10-char blocks fit:
"Online Living Room Design"
[Online Liv] [ing Room D] [esign]
    10     +     10     +   5   = 25 chars
```

### Word Average Method

Average English word = 5 characters
Average with spaces = 6 characters per word

```
Quick estimate: (word count × 6) - 1
"Online Living Room Design" = 4 words
Estimate: (4 × 6) - 1 = 23 chars
Actual: 25 chars (close enough for quick check)
```

**Always verify with exact count for final output.**

---

## Integration

**This standard applies to:**
- heading-master (title optimization)
- heading-master (heading optimization)
- seo-lynx (all SEO work)
- blog-master (meta content)
- Any SEO-related task

**When auditing titles or meta content:**
1. Count using the exact method above
2. Show the breakdown to the user
3. Display the status indicator
4. If near limit, suggest alternatives

---

## Example Audit Output

```markdown
## Title Tag Analysis

**Current:** "Online Living Room Design: See Your Space in 360° First"

| Metric | Value | Target | Status |
|--------|-------|--------|--------|
| Characters | 55 | 55-60 | ✅ |
| Words | 9 | 6-12 | ✅ |

**Breakdown:**
- "Online Living Room Design:" = 26 chars
- " See Your Space in 360°" = 23 chars
- " First" = 6 chars
- **Total: 55 characters** ✅

**Verification:**
Online(6) + sp(1) + Living(6) + sp(1) + Room(4) + sp(1) + Design(6) +
:(1) + sp(1) + See(3) + sp(1) + Your(4) + sp(1) + Space(5) + sp(1) +
in(2) + sp(1) + 360(3) + °(1) + sp(1) + First(5) = **55** ✓
```
