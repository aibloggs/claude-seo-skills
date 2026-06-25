# SEO Lynx Schema Reference

## Schema Validation & Error Fixing

### Common Schema Errors & Fixes

| Error | Cause | Fix |
|-------|-------|-----|
| "Missing field 'name'" | Required property missing | Add required field to schema |
| "Invalid @type" | Typo in schema type | Use exact Schema.org type name |
| "Duplicate @id" | Same ID used twice | Each entity needs unique @id |
| "Missing required field" | Schema incomplete | Check Schema.org for required fields |
| "Invalid date format" | Wrong date string | Use ISO 8601: `2026-01-04T00:00:00Z` |
| "Invalid URL" | Malformed URL | Use full URL with https:// |
| "Breadcrumb position gap" | Position numbers skip | Use sequential: 1, 2, 3... |
| "FAQ without answer" | Empty acceptedAnswer | Each question needs answer |
| "Review without rating" | Missing ratingValue | Add rating 1-5 |
| "HowTo without steps" | Empty step array | Add at least one HowToStep |

### Testing Tools

1. **Google Rich Results Test**: https://search.google.com/test/rich-results
2. **Schema.org Validator**: https://validator.schema.org/
3. **Google Search Console**: Rich results report

---

## BreadcrumbList Schema

**When to use:** Every page except homepage

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Home",
      "item": "https://example.com/"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Interior Design Blog",
      "item": "https://example.com/interior-design/"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "Article Title"
    }
  ]
}
```

**Rules:**
- Position starts at 1
- Last item has no "item" URL (current page)
- Name matches visible breadcrumb text
- Max 5-7 levels recommended

---

## FAQPage Schema

**When to use:** Pages with Q&A content

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How much does interior design cost?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Online interior design costs $199-$999 per room. Local designers charge $1,000-$5,000+ per room."
      }
    },
    {
      "@type": "Question",
      "name": "Is online interior design worth it?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes, online design saves 50-70% compared to traditional designers while providing professional results."
      }
    }
  ]
}
```

**Rules:**
- Each Question needs acceptedAnswer
- Answer text should be comprehensive (40-300 words)
- Max 10 FAQs recommended for rich results
- Don't duplicate questions

---

## Article/BlogPosting Schema

**When to use:** Blog posts, news articles

```json
{
  "@context": "https://schema.org",
  "@type": "Article",
  "@id": "https://example.com/interior-design/post-slug/#article",
  "headline": "Article Title Here",
  "description": "Meta description for the article",
  "image": {
    "@type": "ImageObject",
    "url": "https://example.com/images/article-image.jpg",
    "width": 1200,
    "height": 630
  },
  "datePublished": "2026-01-04T00:00:00Z",
  "dateModified": "2026-01-04T00:00:00Z",
  "author": {
    "@type": "Person",
    "@id": "https://example.com/our-team/jane-smith/#person",
    "name": "Jane Smith",
    "url": "https://example.com/our-team/jane-smith/",
    "image": "https://example.com/images/team/author.jpg",
    "jobTitle": "Lead Interior Designer",
    "worksFor": {
      "@id": "https://example.com/#organization"
    }
  },
  "publisher": {
    "@id": "https://example.com/#organization"
  },
  "mainEntityOfPage": {
    "@id": "https://example.com/interior-design/post-slug/"
  },
  "wordCount": 2500,
  "articleSection": "Design Guides",
  "keywords": ["interior design", "home decor", "design tips"],
  "isPartOf": {
    "@id": "https://example.com/interior-design/#blog"
  }
}
```

**Required fields:** headline, image, datePublished, author, publisher

---

## HowTo Schema

**When to use:** Step-by-step guides, tutorials

```json
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "How to Design a Living Room",
  "description": "Complete guide to designing your living room with professional results.",
  "image": "https://example.com/images/living-room-guide.jpg",
  "totalTime": "PT4H",
  "estimatedCost": {
    "@type": "MonetaryAmount",
    "currency": "USD",
    "value": "5000-15000"
  },
  "supply": [
    {
      "@type": "HowToSupply",
      "name": "Measuring tape"
    },
    {
      "@type": "HowToSupply",
      "name": "Floor plan software"
    }
  ],
  "tool": [
    {
      "@type": "HowToTool",
      "name": "Design software (Photoshop, SketchUp)"
    }
  ],
  "step": [
    {
      "@type": "HowToStep",
      "name": "Measure the room",
      "text": "Start by measuring the length, width, and height of your room.",
      "image": "https://example.com/images/step1.jpg",
      "url": "https://example.com/guide/#step1"
    },
    {
      "@type": "HowToStep",
      "name": "Create a floor plan",
      "text": "Draw a floor plan to scale showing windows, doors, and outlets.",
      "image": "https://example.com/images/step2.jpg",
      "url": "https://example.com/guide/#step2"
    }
  ]
}
```

**Time format:** ISO 8601 duration (PT4H = 4 hours, PT30M = 30 minutes)

---

## Review/AggregateRating Schema

**When to use:** Products, services, businesses with reviews

```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "Example Studio",
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "5.0",
    "bestRating": "5",
    "worstRating": "1",
    "ratingCount": "248",
    "reviewCount": "248"
  }
}
```

**Individual Review:**
```json
{
  "@type": "Review",
  "author": {
    "@type": "Person",
    "name": "John Smith"
  },
  "datePublished": "2026-01-04",
  "reviewBody": "Excellent service! The 3D renders were amazing.",
  "reviewRating": {
    "@type": "Rating",
    "ratingValue": "5",
    "bestRating": "5"
  }
}
```

---

## LocalBusiness Schema

**When to use:** Business homepage, contact page

```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "@id": "https://example.com/#organization",
  "name": "Example Studio",
  "description": "Online interior design services with 3D visualization",
  "url": "https://example.com/",
  "logo": {
    "@type": "ImageObject",
    "url": "https://example.com/images/logo.png",
    "width": 300,
    "height": 60
  },
  "image": "https://example.com/images/office.jpg",
  "telephone": "+1-XXX-XXX-XXXX",
  "email": "info@example.com",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "123 Design Street",
    "addressLocality": "New York",
    "addressRegion": "NY",
    "postalCode": "10001",
    "addressCountry": "US"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": "40.7128",
    "longitude": "-74.0060"
  },
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
      "opens": "09:00",
      "closes": "18:00"
    }
  ],
  "priceRange": "$$$",
  "sameAs": [
    "https://www.facebook.com/example",
    "https://www.instagram.com/example",
    "https://www.pinterest.com/example"
  ],
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "5.0",
    "ratingCount": "248"
  }
}
```

---

## Product Schema

**When to use:** Product pages, shopping recommendations

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Saarinen Dining Table",
  "description": "Iconic tulip base dining table by Eero Saarinen",
  "image": "https://example.com/saarinen-table.jpg",
  "brand": {
    "@type": "Brand",
    "name": "Knoll"
  },
  "offers": {
    "@type": "Offer",
    "url": "https://example.com/buy",
    "priceCurrency": "USD",
    "price": "3995",
    "availability": "https://schema.org/InStock",
    "seller": {
      "@type": "Organization",
      "name": "Design Within Reach"
    }
  },
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "4.8",
    "reviewCount": "156"
  }
}
```

---

## Service Schema

**When to use:** Service pages

```json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "serviceType": "Online Interior Design",
  "provider": {
    "@id": "https://example.com/#organization"
  },
  "name": "Full Room Design Package",
  "description": "Complete interior design service including 3D renders, floor plans, and shopping list.",
  "offers": {
    "@type": "Offer",
    "price": "599",
    "priceCurrency": "USD"
  },
  "areaServed": {
    "@type": "Country",
    "name": "United States"
  }
}
```

---

## WebSite Schema

**When to use:** Homepage only

```json
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "@id": "https://example.com/#website",
  "url": "https://example.com/",
  "name": "Example Studio",
  "description": "Online interior design services",
  "publisher": {
    "@id": "https://example.com/#organization"
  },
  "potentialAction": {
    "@type": "SearchAction",
    "target": {
      "@type": "EntryPoint",
      "urlTemplate": "https://example.com/search?q={search_term_string}"
    },
    "query-input": "required name=search_term_string"
  }
}
```

---

## SiteNavigationElement Schema

**When to use:** Influence sitelinks in search results

```json
{
  "@context": "https://schema.org",
  "@type": "SiteNavigationElement",
  "name": "Main Navigation",
  "hasPart": [
    {
      "@type": "WebPage",
      "name": "Services",
      "url": "https://example.com/services/"
    },
    {
      "@type": "WebPage",
      "name": "Portfolio",
      "url": "https://example.com/interior-design-ideas/"
    },
    {
      "@type": "WebPage",
      "name": "Blog",
      "url": "https://example.com/interior-design/"
    },
    {
      "@type": "WebPage",
      "name": "Pricing",
      "url": "https://example.com/pricing/"
    }
  ]
}
```

---

## Schema Graph Pattern

**Best practice:** Connect all schemas with @id references

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://example.com/#organization",
      "name": "Example Studio"
    },
    {
      "@type": "WebSite",
      "@id": "https://example.com/#website",
      "publisher": {"@id": "https://example.com/#organization"}
    },
    {
      "@type": "WebPage",
      "@id": "https://example.com/page/",
      "isPartOf": {"@id": "https://example.com/#website"}
    },
    {
      "@type": "Article",
      "@id": "https://example.com/page/#article",
      "mainEntityOfPage": {"@id": "https://example.com/page/"},
      "publisher": {"@id": "https://example.com/#organization"}
    }
  ]
}
```

---

## Where to Place Each Schema (Next.js App Router example)

Adapt these locations to your own stack. A typical Next.js App Router project:

| Schema Type | Suggested Location |
|-------------|--------------------|
| LocalBusiness / Organization | Root `app/layout.tsx` (site-wide) |
| WebSite | Root `app/layout.tsx` (site-wide) |
| SiteNavigationElement | Root `app/layout.tsx` (site-wide) |
| Article/BlogPosting | Blog post page (e.g. `app/blog/[slug]/page.tsx`) |
| BreadcrumbList | Shared schema helper (e.g. `lib/schema.ts`) |
| FAQPage | Shared schema helper, rendered when a page has FAQs |
| HowTo | Shared schema helper, rendered for step-by-step guides |

---

## Implementation Checklist

### Homepage
- [ ] Organization/LocalBusiness
- [ ] WebSite with SearchAction
- [ ] SiteNavigationElement
- [ ] AggregateRating

### Blog Index
- [ ] Blog schema
- [ ] BreadcrumbList
- [ ] Publisher reference

### Blog Posts
- [ ] Article/BlogPosting
- [ ] BreadcrumbList
- [ ] Author (Person)
- [ ] FAQPage (if has FAQs)
- [ ] HowTo (if step-by-step)
- [ ] Product (if recommending products)

### Service Pages
- [ ] Service schema
- [ ] BreadcrumbList
- [ ] Offers
- [ ] Provider reference

### Product Recommendations
- [ ] Product schema
- [ ] Offers
- [ ] AggregateRating
- [ ] Brand
