#!/usr/bin/env python3
"""
DOKU Knowledge Base Crawler

Systematic documentation extraction with rate limiting.
Respects DOKU documentation servers with 1-second delays between requests.
"""

import asyncio
import time
from pathlib import Path
from playwright.async_api import async_playwright

# Configuration
BASE_DIR = Path(__file__).parent.parent
DOKU_DIR = BASE_DIR / "knowledge" / "doku"
EVIDENCE_DIR = BASE_DIR.parent / ".sisyphus" / "evidence"

# Rate limiting: 1 second delay between requests
RATE_LIMIT_DELAY = 1.0  # seconds


async def create_delayed_paragraph():
    """Create a Playwright browser instance with rate limiting."""
    playwright = await async_playwright().start()
    browser = await playwright.chromium.launch(headless=True)
    return playwright, browser


async def close_delayed_paragraph(playwright, browser):
    """Close browser and playwright with cleanup."""
    await browser.close()
    await playwright.stop()


async def extract_page_content(url: str, output_file: Path):
    """
    Extract content from a DOKU documentation page.

    Args:
        url: The URL to crawl
        output_file: Path to save extracted content
    """
    playwright, browser = await create_delayed_paragraph()

    try:
        page = await browser.new_page()

        # Navigate to the URL
        await page.goto(url, wait_until="networkidle")

        # Wait for rate limiting
        await asyncio.sleep(RATE_LIMIT_DELAY)

        # Extract page content
        content = await page.content()

        # Save to evidence directory
        evidence_file = EVIDENCE_DIR / f"{output_file.stem}.html"
        evidence_file.write_text(content)

        # Take screenshot for reference
        screenshot_file = EVIDENCE_DIR / f"{output_file.stem}.png"
        await page.screenshot(path=str(screenshot_file))

        print(f"✓ Extracted: {url} -> {evidence_file}")

    finally:
        await close_delayed_paragraph(playwright, browser)


async def crawl_doku_knowledge_base():
    """
    Crawl all DOKU knowledge base pages systematically.

    This provides the framework for systematic extraction.
    Content extraction logic will be implemented per knowledge file.
    """
    # Knowledge base pages structure
    knowledge_files = [
        {
            "name": "00-doku-overview-and-testing.md",
            "url": "https://docs.doku.io/v1.5/",
            "section": "Overview and Testing",
        },
        {
            "name": "01-auth-and-signature.md",
            "url": "https://docs.doku.io/v1.5/authentication/",
            "section": "Authentication and Signature",
        },
        {
            "name": "02-direct-api-va.md",
            "url": "https://docs.doku.io/v1.5/payment-methods/virtual-account/",
            "section": "Direct API - Virtual Account",
        },
        {
            "name": "03-direct-api-qris-ewallet.md",
            "url": "https://docs.doku.io/v1.5/payment-methods/qris-ewallet/",
            "section": "Direct API - QRIS & E-Wallet",
        },
        {
            "name": "04-doku-checkout-api.md",
            "url": "https://docs.doku.io/v1.5/payment-methods/checkout/",
            "section": "DOKU Checkout API",
        },
        {
            "name": "05-check-status-api.md",
            "url": "https://docs.doku.io/v1.5/check-status/",
            "section": "Check Status API",
        },
        {
            "name": "06-webhook-handler.md",
            "url": "https://docs.doku.io/v1.5/webhooks/",
            "section": "Webhook Handler",
        },
        {
            "name": "07-payout-api.md",
            "url": "https://docs.doku.io/v1.5/payout/",
            "section": "Payout API",
        },
    ]

    print("=" * 60)
    print("DOKU Knowledge Base Crawler")
    print("=" * 60)
    print(f"Rate Limit: {RATE_LIMIT_DELAY}s delay between requests")
    print(f"Output Directory: {DOKU_DIR}")
    print(f"Evidence Directory: {EVIDENCE_DIR}")
    print("=" * 60)

    # Create template files for all knowledge files
    for file_info in knowledge_files:
        output_file = DOKU_DIR / file_info["name"]

        if not output_file.exists():
            # Create template with metadata
            template_content = f"""# {file_info["section"]}

## Overview
<!-- Insert overview from DOKU documentation -->

## API Endpoints

### {{Endpoint Name}}
- **Method**: {{GET|POST|PUT|DELETE}}
- **URL**: {{endpoint URL}}
- **Auth**: {{required/optional}}
- **Rate Limit**: {{requests per second}}

#### Request
| Field | Type | Description |
|-------|------|-------------|
| {{field}} | {{type}} | {{description}} |

#### Response
| Field | Type | Description |
|-------|------|-------------|
| {{field}} | {{type}} | {{description}} |

#### Example Request
```json
{{JSON payload}}
```

#### Example Response
```json
{{JSON response}}
```

#### Error Codes
| Code | Description |
|------|-------------|
| {{code}} | {{description}} |

---
*Extracted from: {file_info["url"]}*
*Last crawled: {{date}}*
"""
            output_file.write_text(template_content)
            print(f"✓ Created template: {output_file.name}")
        else:
            print(f"- Template exists: {output_file.name}")

    print("=" * 60)
    print(f"Total templates: {len(knowledge_files)}")
    print("Next steps:")
    print("1. Review each template for structure")
    print("2. Extract content from DOKU documentation")
    print("3. Update templates with actual API specifications")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(crawl_doku_knowledge_base())
