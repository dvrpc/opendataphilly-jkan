#!/usr/bin/env python3
"""
Sync DVRPC datasets from catalog.dvrpc.org into JKAN format.

This script is idempotent — run it repeatedly to keep the catalog in sync.
- New datasets in CKAN get added
- Changed datasets in CKAN get updated
- Datasets removed from CKAN get removed from _datasets/

Usage:
    python import/dvrpc_import.py                  # preview changes
    python import/dvrpc_import.py --write           # apply changes
    python import/dvrpc_import.py --write --dry-run # show what would happen
"""

import argparse
import re
import unicodedata
from pathlib import Path

import requests
import yaml

CKAN_BASE = "https://catalog.dvrpc.org/api/3/action"
ORG_TITLE = "Delaware Valley Regional Planning Commission (DVRPC)"
REPO_ROOT = Path(__file__).resolve().parent.parent
DATASETS_DIR = REPO_ROOT / "_datasets"

# Map DVRPC CKAN categories to JKAN categories.
# JKAN categories: Arts / Culture / History, Budget / Finance, Economy, Education,
# Elections / Politics, Environment, Food, Health / Human Services, Parks / Recreation,
# Planning / Zoning, Public Safety, Real Estate / Land Records, Transportation
CATEGORY_MAP = {
    "Bicycle & Pedestrian": ["Transportation"],
    "Boundaries": ["Planning / Zoning"],
    "Demographics & Housing": ["Real Estate / Land Records", "Planning / Zoning"],
    "Economy": ["Economy"],
    "Environment": ["Environment"],
    "Equity & Diversity": ["Planning / Zoning"],
    "Freight & Aviation": ["Transportation"],
    "Imagery": ["Environment", "Planning / Zoning", "Real Estate / Land Records"],
    "Long-Range Plan": ["Planning / Zoning"],
    "Planning": ["Planning / Zoning"],
    "Roadways": ["Transportation"],
    "Safety & Health": ["Public Safety"],
    "TIP": ["Transportation", "Planning / Zoning"],
    "Transit": ["Transportation"],
}

# Posting frequency to JKAN modified field (ISO 8601 repeating interval)
FREQUENCY_MAP = {
    "daily": "R/P1D",
    "weekly": "R/P1W",
    "monthly": "R/P1M",
    "annually": "R/P1Y",
    "as_needed": None,
    "not_planned": None,
}


def parse_source(value):
    """Parse PostgreSQL array-style source strings like {"Org A","Org B"} into a plain string."""
    if not value:
        return None
    value = value.strip()
    if value.startswith("{") and value.endswith("}"):
        inner = value[1:-1]
        parts = [p.strip().strip('"') for p in re.split(r'","', inner)]
        return ", ".join(p for p in parts if p)
    return value


def slugify(value):
    value = str(value)
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    value = re.sub(r"[^\w\s-]", "", value.lower())
    return re.sub(r"[-\s]+", "-", value).strip("-_")


def dvrpc_slug(title):
    slug = slugify(title)
    if not slug.startswith("dvrpc-"):
        slug = "dvrpc-" + slug
    return slug


def fetch_all_datasets():
    """Fetch all public datasets from DVRPC CKAN."""
    datasets = []
    rows = 100
    start = 0
    while True:
        resp = requests.get(
            f"{CKAN_BASE}/package_search",
            params={"rows": rows, "start": start},
            timeout=30,
        )
        resp.raise_for_status()
        results = resp.json()["result"]["results"]
        if not results:
            break
        datasets.extend(results)
        start += rows
    return datasets


def make_resource(r):
    """Convert CKAN resource to JKAN resource, skipping internal/redundant resources."""
    url = r.get("url", "")
    name = (r.get("name") or "").lower()
    # Skip internal file paths (V:\..., \\server\...)
    if url.startswith("V:") or url.startswith("\\\\"):
        return None
    fmt = (r.get("format") or "").upper()
    # Skip ESRI Feature Class (internal), Metadata XML, and GIS Catalog links
    if "ESRI" in fmt or "FEATURE" in fmt:
        return None
    if "XML" in fmt:
        return None
    if "dvrpc-dvrpcgis.opendata.arcgis.com" in url:
        return None
    # Normalize common format names
    if "GEOJSON" in fmt or "GEO+JSON" in fmt:
        fmt = "GeoJSON"
    elif "JSON" in fmt:
        fmt = "API"
    elif fmt in ("SHP", "SHAPEFILE"):
        fmt = "SHP"
    elif "HTML" in fmt or "TEXT/HTML" in fmt:
        fmt = "HTML"
    return {
        "name": r.get("name") or r.get("description") or fmt,
        "url": url,
        "format": fmt,
        "description": r.get("description") or "",
    }


def make_dataset(ds):
    """Convert a CKAN dataset dict to JKAN frontmatter dict."""
    # Map categories
    ckan_cats = ds.get("category") or []
    if isinstance(ckan_cats, str):
        ckan_cats = [ckan_cats]
    jkan_cats = []
    for cat in ckan_cats:
        jkan_cats.extend(CATEGORY_MAP.get(cat, []))
    # Deduplicate while preserving order
    seen = set()
    jkan_cats = [c for c in jkan_cats if not (c in seen or seen.add(c))]

    # Map resources, filtering out internal/redundant ones
    resources = []
    for r in ds.get("resources", []):
        mapped = make_resource(r)
        if mapped:
            resources.append(mapped)

    # Add link to full catalog item
    ckan_slug = ds.get("name", "")
    catalog_url = f"https://catalog.dvrpc.org/dataset/{ckan_slug}"
    resources.append({
        "name": "Full Metadata on DVRPC Data Catalog",
        "url": catalog_url,
        "format": "HTML",
        "description": "",
    })

    # Map posting frequency
    freq = ds.get("posting_frequency") or "not_planned"
    modified = FREQUENCY_MAP.get(freq)

    # Truncate notes to 700 chars, breaking at last word boundary
    raw_notes = (ds.get("notes") or "").strip()
    if len(raw_notes) > 700:
        truncated = raw_notes[:700].rsplit(" ", 1)[0]
        notes = truncated + "..."
    else:
        notes = raw_notes
    # Normalize newlines for markdown paragraph breaks
    notes = re.sub(r"\n+", "\n\n", notes)

    return {
        "area_of_interest": "Greater Philadelphia region",
        "category": jkan_cats or None,
        "created": ds.get("metadata_created"),
        "license": ds.get("license_title"),
        "maintainer": ds.get("staff_contact") or ORG_TITLE,
        "maintainer_email": ds.get("staff_contact_email") or "data@dvrpc.org",
        "maintainer_link": catalog_url,
        "maintainer_phone": None,
        "modified": modified,
        "notes": notes,
        "organization": ORG_TITLE,
        "resources": resources,
        "schema": "philadelphia",
        "source": parse_source(ds.get("source")) or ORG_TITLE,
        "tags": [t.get("display_name") for t in ds.get("tags", [])],
        "time_period": None,
        "title": ds["title"],
        "usage": ds.get("use_limitations"),
    }


def parse_frontmatter(filepath):
    """Parse YAML frontmatter from a markdown file. Returns dict or None."""
    try:
        text = filepath.read_text()
        if not text.startswith("---"):
            return None
        # Find closing --- that sits on its own line (not embedded in content)
        lines = text.split("\n")
        end_line = None
        for i, line in enumerate(lines[1:], start=1):
            if line.strip() == "---":
                end_line = i
        # Use the last --- on its own line (the closing delimiter)
        if end_line is None:
            return None
        frontmatter_text = "\n".join(lines[1:end_line])
        return yaml.safe_load(frontmatter_text)
    except (ValueError, yaml.YAMLError):
        pass
    return None


def find_dvrpc_datasets():
    """Find all existing dataset files in _datasets/ that belong to DVRPC.
    Returns {slug: (filepath, frontmatter)} for content comparison."""
    dvrpc_files = {}
    for filepath in DATASETS_DIR.glob("*.md"):
        frontmatter = parse_frontmatter(filepath)
        if frontmatter and frontmatter.get("organization") == ORG_TITLE:
            dvrpc_files[filepath.stem] = (filepath, frontmatter)
    return dvrpc_files


def write_dataset(frontmatter, dry_run=False):
    """Write a JKAN dataset markdown file. Returns the filename."""
    filename = dvrpc_slug(frontmatter["title"]) + ".md"
    filepath = DATASETS_DIR / filename
    if dry_run:
        return filename

    content = "---\n" + yaml.dump(frontmatter, default_flow_style=False, allow_unicode=True) + "---\n"
    filepath.write_text(content)
    return filename


def remove_dataset(filepath, dry_run=False):
    """Remove a dataset file."""
    if not dry_run:
        filepath.unlink()


def main():
    parser = argparse.ArgumentParser(description="Sync DVRPC datasets into JKAN")
    parser.add_argument("--write", action="store_true", help="Apply changes to _datasets/")
    parser.add_argument("--dry-run", action="store_true", help="Show what would happen without making changes")
    args = parser.parse_args()

    print(f"Fetching datasets from {CKAN_BASE}...")
    datasets = fetch_all_datasets()
    print(f"Found {len(datasets)} datasets in CKAN")

    # Find existing DVRPC-owned files by reading frontmatter
    existing_dvrpc = find_dvrpc_datasets()
    print(f"Found {len(existing_dvrpc)} existing DVRPC datasets in _datasets/\n")

    # Track which DVRPC files are still current
    current_slugs = set()
    new_count = 0
    changed_count = 0
    unchanged_count = 0
    skip_count = 0

    for ds in sorted(datasets, key=lambda d: d["title"]):
        if ds.get("private") or ds.get("state") != "active":
            skip_count += 1
            continue

        frontmatter = make_dataset(ds)

        # Skip datasets with no public resources
        if not frontmatter["resources"]:
            skip_count += 1
            continue

        slug = dvrpc_slug(frontmatter["title"])
        current_slugs.add(slug)

        if slug in existing_dvrpc:
            _, existing_fm = existing_dvrpc[slug]
            # Compare what matters: normalize both to YAML strings for reliable diff
            new_yaml = yaml.dump(frontmatter, default_flow_style=False)
            old_yaml = yaml.dump(existing_fm, default_flow_style=False)
            if new_yaml == old_yaml:
                unchanged_count += 1
                continue
            changed_count += 1
            status = "CHANGED"
        else:
            new_count += 1
            status = "NEW"

        if args.write:
            write_dataset(frontmatter, dry_run=args.dry_run)
            action = "would write" if args.dry_run else "wrote"
            print(f"  [{status}] {action}: {slug}.md - {frontmatter['title']}")
        else:
            print(f"  [{status}] {slug}.md - {frontmatter['title']}")

    # Find DVRPC datasets that are no longer in CKAN
    stale = {slug: path for slug, (path, _) in existing_dvrpc.items() if slug not in current_slugs}
    remove_count = len(stale)

    for slug, filepath in sorted(stale.items()):
        if args.write:
            remove_dataset(filepath, dry_run=args.dry_run)
            action = "would remove" if args.dry_run else "removed"
            print(f"  [REMOVE] {action}: {slug}.md")
        else:
            print(f"  [REMOVE] {slug}.md")

    print(f"\nSummary: {new_count} new, {changed_count} changed, {unchanged_count} unchanged, {remove_count} removed, {skip_count} skipped")
    if not args.write:
        print("\nThis was a preview. Run with --write to apply changes (or --write --dry-run to simulate).")


if __name__ == "__main__":
    main()
