#!/usr/bin/env python3
"""
Blog Master Analyzer - Automated content metrics extraction

Usage:
    python analyze-blog.py <file_path> <primary_keyword> [--json]

Example:
    python analyze-blog.py content/posts/my-article.mdx "online interior design"
    python analyze-blog.py content/posts/my-article.mdx "online interior design" --json

Outputs:
    - Word count
    - Keyword density and placement
    - Heading structure
    - Paragraph statistics
    - Readability scores (Flesch-Kincaid)
    - Link counts (internal/external)
    - Image alt text coverage
"""

import sys
import re
import json
import math
from pathlib import Path
from collections import Counter
from typing import Dict, List, Tuple, Any


def strip_frontmatter(content: str) -> Tuple[Dict[str, Any], str]:
    """Extract YAML frontmatter and return remaining content."""
    frontmatter = {}
    body = content

    if content.startswith('---'):
        parts = content.split('---', 2)
        if len(parts) >= 3:
            fm_text = parts[1].strip()
            body = parts[2].strip()

            # Simple YAML parsing
            current_key = None
            for line in fm_text.split('\n'):
                if ':' in line and not line.strip().startswith('-'):
                    key, val = line.split(':', 1)
                    key = key.strip()
                    val = val.strip().strip('"').strip("'")
                    if val:
                        frontmatter[key] = val
                    else:
                        frontmatter[key] = []
                        current_key = key
                elif line.strip().startswith('-') and current_key:
                    item = line.strip().lstrip('- ').strip('"').strip("'")
                    frontmatter[current_key].append(item)

    return frontmatter, body


def strip_mdx_components(content: str) -> str:
    """Remove MDX/JSX components and code blocks for text analysis."""
    # Remove code blocks
    content = re.sub(r'```[\s\S]*?```', '', content)
    content = re.sub(r'`[^`]+`', '', content)

    # Remove MDX/JSX components (self-closing and paired)
    content = re.sub(r'<[A-Z][^>]*\/>', '', content)
    content = re.sub(r'<[A-Z][^>]*>[\s\S]*?<\/[A-Z][^>]*>', '', content)

    # Remove HTML comments
    content = re.sub(r'<!--[\s\S]*?-->', '', content)

    # Remove import statements
    content = re.sub(r'^import\s+.*$', '', content, flags=re.MULTILINE)

    # Remove export statements
    content = re.sub(r'^export\s+.*$', '', content, flags=re.MULTILINE)

    return content


def extract_headings(content: str) -> Dict[str, List[str]]:
    """Extract all headings by level."""
    headings = {'h1': [], 'h2': [], 'h3': [], 'h4': []}

    for line in content.split('\n'):
        line = line.strip()
        if line.startswith('#### '):
            headings['h4'].append(line[5:].strip())
        elif line.startswith('### '):
            headings['h3'].append(line[4:].strip())
        elif line.startswith('## '):
            headings['h2'].append(line[3:].strip())
        elif line.startswith('# '):
            headings['h1'].append(line[2:].strip())

    return headings


def extract_links(content: str) -> Dict[str, List[str]]:
    """Extract internal and external links."""
    # Markdown links: [text](url)
    link_pattern = r'\[([^\]]+)\]\(([^)]+)\)'
    links = {'internal': [], 'external': []}

    for match in re.finditer(link_pattern, content):
        text, url = match.groups()
        url = url.split()[0]  # Remove title if present

        if url.startswith('/') or url.startswith('#'):
            links['internal'].append(url)
        elif url.startswith('http'):
            links['external'].append(url)

    return links


def extract_images(content: str) -> Dict[str, Any]:
    """Extract images and alt text."""
    # Markdown images: ![alt](src)
    img_pattern = r'!\[([^\]]*)\]\(([^)]+)\)'
    images = {'total': 0, 'with_alt': 0, 'without_alt': [], 'all': []}

    for match in re.finditer(img_pattern, content):
        alt, src = match.groups()
        images['total'] += 1
        images['all'].append({'src': src, 'alt': alt})

        if alt.strip():
            images['with_alt'] += 1
        else:
            images['without_alt'].append(src)

    # Also check for MDX Image components
    mdx_img_pattern = r'<(?:Image|BlogImage|BlogImageFull)[^>]*(?:src|path)=["\']([^"\']+)["\'][^>]*(?:alt=["\']([^"\']*)["\'])?[^>]*>'
    for match in re.finditer(mdx_img_pattern, content):
        src = match.group(1)
        alt = match.group(2) if match.group(2) else ''
        images['total'] += 1
        images['all'].append({'src': src, 'alt': alt})

        if alt.strip():
            images['with_alt'] += 1
        else:
            images['without_alt'].append(src)

    return images


def get_plain_text(content: str) -> str:
    """Convert markdown to plain text for analysis."""
    text = strip_mdx_components(content)

    # Remove markdown formatting
    text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)  # Links
    text = re.sub(r'!\[[^\]]*\]\([^)]+\)', '', text)  # Images
    text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)  # Bold
    text = re.sub(r'\*([^*]+)\*', r'\1', text)  # Italic
    text = re.sub(r'~~([^~]+)~~', r'\1', text)  # Strikethrough
    text = re.sub(r'^#+\s+', '', text, flags=re.MULTILINE)  # Headings
    text = re.sub(r'^[-*+]\s+', '', text, flags=re.MULTILINE)  # Lists
    text = re.sub(r'^\d+\.\s+', '', text, flags=re.MULTILINE)  # Ordered lists
    text = re.sub(r'^>\s+', '', text, flags=re.MULTILINE)  # Blockquotes
    text = re.sub(r'\|[^|]+\|', '', text)  # Tables
    text = re.sub(r'^[-|:\s]+$', '', text, flags=re.MULTILINE)  # Table separators

    return text


def count_words(text: str) -> int:
    """Count words in text."""
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
    return len(words)


def count_sentences(text: str) -> int:
    """Count sentences in text."""
    # Split on sentence-ending punctuation
    sentences = re.split(r'[.!?]+', text)
    # Filter out empty strings
    sentences = [s.strip() for s in sentences if s.strip()]
    return len(sentences)


def count_syllables(word: str) -> int:
    """Estimate syllable count for a word."""
    word = word.lower()
    if len(word) <= 3:
        return 1

    # Count vowel groups
    vowels = 'aeiouy'
    count = 0
    prev_vowel = False

    for char in word:
        is_vowel = char in vowels
        if is_vowel and not prev_vowel:
            count += 1
        prev_vowel = is_vowel

    # Adjust for silent e
    if word.endswith('e'):
        count -= 1

    # Ensure at least 1 syllable
    return max(1, count)


def calculate_readability(text: str) -> Dict[str, float]:
    """Calculate readability metrics."""
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
    word_count = len(words)
    sentence_count = count_sentences(text)

    if word_count == 0 or sentence_count == 0:
        return {
            'flesch_reading_ease': 0,
            'flesch_kincaid_grade': 0,
            'avg_sentence_length': 0,
            'avg_syllables_per_word': 0
        }

    syllable_count = sum(count_syllables(w) for w in words)

    avg_sentence_length = word_count / sentence_count
    avg_syllables = syllable_count / word_count

    # Flesch Reading Ease
    flesch = 206.835 - (1.015 * avg_sentence_length) - (84.6 * avg_syllables)
    flesch = max(0, min(100, flesch))

    # Flesch-Kincaid Grade Level
    grade = (0.39 * avg_sentence_length) + (11.8 * avg_syllables) - 15.59
    grade = max(0, grade)

    return {
        'flesch_reading_ease': round(flesch, 1),
        'flesch_kincaid_grade': round(grade, 1),
        'avg_sentence_length': round(avg_sentence_length, 1),
        'avg_syllables_per_word': round(avg_syllables, 2)
    }


def analyze_paragraphs(content: str) -> Dict[str, Any]:
    """Analyze paragraph structure."""
    text = strip_mdx_components(content)

    # Split into paragraphs (blank lines)
    paragraphs = re.split(r'\n\s*\n', text)
    paragraphs = [p.strip() for p in paragraphs if p.strip()]

    # Filter out headings and lists
    prose_paragraphs = []
    for p in paragraphs:
        if not p.startswith('#') and not p.startswith('-') and not p.startswith('*'):
            if len(p) > 20:  # Minimum length to be a paragraph
                prose_paragraphs.append(p)

    if not prose_paragraphs:
        return {
            'total': 0,
            'avg_sentences': 0,
            'under_4_sentences_pct': 0,
            'too_long': []
        }

    paragraph_stats = []
    too_long = []

    for i, p in enumerate(prose_paragraphs):
        sentences = count_sentences(p)
        paragraph_stats.append(sentences)
        if sentences > 4:
            too_long.append(i + 1)

    avg_sentences = sum(paragraph_stats) / len(paragraph_stats)
    under_4 = sum(1 for s in paragraph_stats if s <= 4)
    under_4_pct = (under_4 / len(paragraph_stats)) * 100

    return {
        'total': len(prose_paragraphs),
        'avg_sentences': round(avg_sentences, 1),
        'under_4_sentences_pct': round(under_4_pct, 1),
        'too_long': too_long
    }


def calculate_keyword_density(text: str, keyword: str) -> Dict[str, Any]:
    """Calculate keyword density and find occurrences."""
    text_lower = text.lower()
    keyword_lower = keyword.lower()

    # Count words
    words = re.findall(r'\b[a-zA-Z]+\b', text_lower)
    word_count = len(words)

    # Count exact keyword occurrences
    pattern = r'\b' + re.escape(keyword_lower) + r'\b'
    occurrences = len(re.findall(pattern, text_lower))

    # Count keyword words for multi-word keywords
    keyword_words = keyword_lower.split()
    keyword_word_count = len(keyword_words)

    # Calculate density
    if word_count > 0:
        density = (occurrences * keyword_word_count / word_count) * 100
    else:
        density = 0

    return {
        'keyword': keyword,
        'occurrences': occurrences,
        'word_count': word_count,
        'density_pct': round(density, 2)
    }


def check_keyword_placement(content: str, keyword: str, frontmatter: Dict) -> Dict[str, Any]:
    """Check where keyword appears in content."""
    keyword_lower = keyword.lower()
    pattern = r'\b' + re.escape(keyword_lower) + r'\b'

    # Extract components
    headings = extract_headings(content)
    plain_text = get_plain_text(content)

    # Split into sections
    lines = plain_text.split('\n')
    first_100_words = ' '.join(plain_text.split()[:100]).lower()

    # Get last paragraph as conclusion
    paragraphs = [p.strip() for p in re.split(r'\n\s*\n', plain_text) if p.strip()]
    conclusion = paragraphs[-1].lower() if paragraphs else ''

    # Check title from frontmatter
    title = frontmatter.get('title', '').lower()

    # Check H1
    h1_text = ' '.join(headings['h1']).lower()

    # Check H2s
    h2_with_keyword = []
    for h2 in headings['h2']:
        if re.search(pattern, h2.lower()):
            h2_with_keyword.append(h2)

    return {
        'in_title': bool(re.search(pattern, title)),
        'title_text': frontmatter.get('title', ''),
        'in_h1': bool(re.search(pattern, h1_text)),
        'h1_text': headings['h1'][0] if headings['h1'] else '',
        'in_first_100_words': bool(re.search(pattern, first_100_words)),
        'in_h2s': len(h2_with_keyword),
        'h2s_with_keyword': h2_with_keyword,
        'total_h2s': len(headings['h2']),
        'in_conclusion': bool(re.search(pattern, conclusion))
    }


def check_heading_hierarchy(headings: Dict[str, List[str]], frontmatter: Dict[str, Any] = None) -> Dict[str, Any]:
    """Check heading hierarchy for issues."""
    issues = []

    # Check for multiple H1s (consider frontmatter title as H1 for MDX)
    h1_count = len(headings['h1'])
    has_frontmatter_title = frontmatter and frontmatter.get('title')

    if h1_count == 0 and not has_frontmatter_title:
        issues.append('Missing H1')
    elif h1_count > 1:
        issues.append(f'Multiple H1s found: {h1_count}')
    elif h1_count == 1 and has_frontmatter_title:
        issues.append('Both frontmatter title and markdown H1 present')

    # Check for heading level skips
    has_h2 = len(headings['h2']) > 0
    has_h3 = len(headings['h3']) > 0
    has_h4 = len(headings['h4']) > 0

    if has_h3 and not has_h2:
        issues.append('H3 without H2 (skipped level)')
    if has_h4 and not has_h3:
        issues.append('H4 without H3 (skipped level)')

    # Effective H1 count (markdown H1 or frontmatter title)
    effective_h1 = h1_count if h1_count > 0 else (1 if has_frontmatter_title else 0)

    return {
        'h1_count': h1_count,
        'h1_from_frontmatter': has_frontmatter_title and h1_count == 0,
        'effective_h1': effective_h1,
        'h2_count': len(headings['h2']),
        'h3_count': len(headings['h3']),
        'h4_count': len(headings['h4']),
        'issues': issues,
        'valid': len(issues) == 0
    }


def find_answer_first_block(content: str) -> Dict[str, Any]:
    """Check for answer-first block in intro."""
    # Get first 500 characters after H1
    lines = content.split('\n')
    after_h1 = False
    intro_text = ''

    for line in lines:
        if line.strip().startswith('# '):
            after_h1 = True
            continue
        if after_h1:
            if line.strip().startswith('## '):
                break
            intro_text += line + '\n'
            if len(intro_text) > 500:
                break

    # Look for bold text or emphasized text
    bold_pattern = r'\*\*([^*]+)\*\*'
    bold_matches = re.findall(bold_pattern, intro_text)

    # Get first paragraph
    paragraphs = [p.strip() for p in intro_text.split('\n\n') if p.strip()]
    first_para = paragraphs[0] if paragraphs else ''

    # Count words in first paragraph
    first_para_words = count_words(first_para)

    return {
        'found': len(bold_matches) > 0 and first_para_words > 30,
        'first_paragraph_words': first_para_words,
        'has_bold': len(bold_matches) > 0,
        'bold_text': bold_matches[0] if bold_matches else None,
        'position': len(first_para) if first_para else 0
    }


def analyze_blog(file_path: str, keyword: str) -> Dict[str, Any]:
    """Main analysis function."""
    path = Path(file_path)

    if not path.exists():
        return {'error': f'File not found: {file_path}'}

    content = path.read_text(encoding='utf-8')
    frontmatter, body = strip_frontmatter(content)

    # Get plain text for analysis
    plain_text = get_plain_text(body)

    # Extract components
    headings = extract_headings(body)
    links = extract_links(body)
    images = extract_images(body)

    # Calculate metrics
    keyword_density = calculate_keyword_density(plain_text, keyword)
    keyword_placement = check_keyword_placement(body, keyword, frontmatter)
    heading_hierarchy = check_heading_hierarchy(headings, frontmatter)
    readability = calculate_readability(plain_text)
    paragraphs = analyze_paragraphs(body)
    answer_first = find_answer_first_block(body)

    return {
        'file': str(path),
        'frontmatter': frontmatter,
        'keyword_analysis': {
            **keyword_density,
            'placement': keyword_placement
        },
        'structure': {
            'headings': headings,
            'hierarchy': heading_hierarchy,
            'paragraphs': paragraphs,
            'answer_first': answer_first
        },
        'links': {
            'internal_count': len(links['internal']),
            'external_count': len(links['external']),
            'internal': links['internal'],
            'external': links['external']
        },
        'images': {
            'total': images['total'],
            'with_alt': images['with_alt'],
            'alt_coverage_pct': round((images['with_alt'] / images['total'] * 100) if images['total'] > 0 else 100, 1),
            'missing_alt': images['without_alt']
        },
        'readability': readability,
        'word_count': keyword_density['word_count']
    }


def format_report(analysis: Dict[str, Any]) -> str:
    """Format analysis as human-readable report."""
    if 'error' in analysis:
        return f"Error: {analysis['error']}"

    lines = []
    lines.append("=" * 60)
    lines.append("BLOG MASTER ANALYSIS REPORT")
    lines.append("=" * 60)
    lines.append(f"\nFile: {analysis['file']}")
    lines.append(f"Primary Keyword: {analysis['keyword_analysis']['keyword']}")

    # Word count and keyword density
    lines.append(f"\n{'='*40}")
    lines.append("KEYWORD ANALYSIS")
    lines.append(f"{'='*40}")
    kw = analysis['keyword_analysis']
    lines.append(f"Word Count: {kw['word_count']:,}")
    lines.append(f"Keyword Occurrences: {kw['occurrences']}")
    lines.append(f"Keyword Density: {kw['density_pct']}%")

    density_status = "OK" if 1.0 <= kw['density_pct'] <= 2.0 else "NEEDS ATTENTION"
    lines.append(f"Density Status: {density_status}")

    # Keyword placement
    lines.append(f"\nKeyword Placement:")
    pl = kw['placement']
    lines.append(f"  In Title: {'YES' if pl['in_title'] else 'NO'}")
    lines.append(f"  In H1: {'YES' if pl['in_h1'] else 'NO'}")
    lines.append(f"  In First 100 Words: {'YES' if pl['in_first_100_words'] else 'NO'}")
    lines.append(f"  In H2s: {pl['in_h2s']}/{pl['total_h2s']}")
    lines.append(f"  In Conclusion: {'YES' if pl['in_conclusion'] else 'NO'}")

    # Structure
    lines.append(f"\n{'='*40}")
    lines.append("CONTENT STRUCTURE")
    lines.append(f"{'='*40}")
    struct = analysis['structure']
    h = struct['hierarchy']
    h1_source = "(from frontmatter)" if h.get('h1_from_frontmatter') else "(from markdown)"
    h1_status = 'OK' if h.get('effective_h1', h['h1_count']) == 1 else 'ISSUE'
    lines.append(f"H1 Count: {h.get('effective_h1', h['h1_count'])} {h1_source} {h1_status}")
    lines.append(f"H2 Count: {h['h2_count']}")
    lines.append(f"H3 Count: {h['h3_count']}")
    lines.append(f"Hierarchy Valid: {'YES' if h['valid'] else 'NO - ' + ', '.join(h['issues'])}")

    # Paragraphs
    p = struct['paragraphs']
    lines.append(f"\nParagraph Stats:")
    lines.append(f"  Total Paragraphs: {p['total']}")
    lines.append(f"  Avg Sentences/Para: {p['avg_sentences']}")
    lines.append(f"  Under 4 Sentences: {p['under_4_sentences_pct']}%")

    # Answer-first
    af = struct['answer_first']
    lines.append(f"\nAnswer-First Block:")
    lines.append(f"  Found: {'YES' if af['found'] else 'NO'}")
    lines.append(f"  First Para Words: {af['first_paragraph_words']}")
    lines.append(f"  Has Bold: {'YES' if af['has_bold'] else 'NO'}")

    # Links
    lines.append(f"\n{'='*40}")
    lines.append("LINKS")
    lines.append(f"{'='*40}")
    lnk = analysis['links']
    lines.append(f"Internal Links: {lnk['internal_count']}")
    lines.append(f"External Links: {lnk['external_count']}")

    # Images
    lines.append(f"\n{'='*40}")
    lines.append("IMAGES")
    lines.append(f"{'='*40}")
    img = analysis['images']
    lines.append(f"Total Images: {img['total']}")
    lines.append(f"With Alt Text: {img['with_alt']}/{img['total']}")
    lines.append(f"Alt Coverage: {img['alt_coverage_pct']}%")

    # Readability
    lines.append(f"\n{'='*40}")
    lines.append("READABILITY")
    lines.append(f"{'='*40}")
    rd = analysis['readability']
    lines.append(f"Flesch Reading Ease: {rd['flesch_reading_ease']}")
    lines.append(f"Flesch-Kincaid Grade: {rd['flesch_kincaid_grade']}")
    lines.append(f"Avg Sentence Length: {rd['avg_sentence_length']} words")
    lines.append(f"Avg Syllables/Word: {rd['avg_syllables_per_word']}")

    # Grade interpretation
    if rd['flesch_reading_ease'] >= 60:
        grade_text = "Good (8th-9th grade)"
    elif rd['flesch_reading_ease'] >= 50:
        grade_text = "Fairly Difficult (10th-12th grade)"
    else:
        grade_text = "Difficult (College+)"
    lines.append(f"Readability Level: {grade_text}")

    lines.append(f"\n{'='*60}")

    return '\n'.join(lines)


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    file_path = sys.argv[1]
    keyword = sys.argv[2]
    json_output = '--json' in sys.argv

    analysis = analyze_blog(file_path, keyword)

    if json_output:
        print(json.dumps(analysis, indent=2))
    else:
        print(format_report(analysis))


if __name__ == '__main__':
    main()
