#!/usr/bin/env python3
"""
Copy referenced documentation files to skills/dolphindb/docs/ directory.
"""
import re
import os
import shutil
from pathlib import Path

# Base paths
SKILLS_DIR = Path("/Users/jzchen/Documents/GitHub/pg-aiguide/skills/dolphindb")
DOCS_SOURCE = Path("/Users/jzchen/Documents/GitHub/pg-aiguide/dolphindbdocs")
DOCS_TARGET = SKILLS_DIR / "docs"

def extract_doc_references(skill_file):
    """Extract all documentation file references from a skill file."""
    with open(skill_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    pattern = r'file:///Users/jzchen/Documents/GitHub/pg-aiguide/dolphindbdocs/([^)]+\.md)'
    matches = re.findall(pattern, content)
    
    return matches

def copy_documentation_files():
    """Copy all referenced documentation files to docs/ directory."""
    # Extract all references
    skill_files = list(SKILLS_DIR.glob("*.md"))
    all_refs = set()
    
    for skill_file in skill_files:
        refs = extract_doc_references(skill_file)
        all_refs.update(refs)
    
    print(f"Found {len(all_refs)} unique documentation files to copy")
    
    # Create docs directory
    DOCS_TARGET.mkdir(exist_ok=True)
    
    # Copy files
    copied = 0
    skipped = 0
    missing = []
    
    for ref in sorted(all_refs):
        source_path = DOCS_SOURCE / ref
        target_path = DOCS_TARGET / ref
        
        # Handle URL-encoded filenames
        if '%21' in str(source_path):
            # Try with ! instead of %21
            source_path_alt = Path(str(source_path).replace('%21', '!'))
            if source_path_alt.exists():
                source_path = source_path_alt
        
        if not source_path.exists():
            missing.append(ref)
            continue
        
        # Create target directory
        target_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Copy file
        try:
            shutil.copy2(source_path, target_path)
            copied += 1
            if copied % 50 == 0:
                print(f"  Copied {copied} files...")
        except Exception as e:
            print(f"  Error copying {ref}: {e}")
            skipped += 1
    
    print(f"\n✓ Copied {copied} files")
    if skipped:
        print(f"⚠ Skipped {skipped} files (errors)")
    if missing:
        print(f"⚠ Missing {len(missing)} files:")
        for m in missing[:5]:
            print(f"    {m}")
        if len(missing) > 5:
            print(f"    ... and {len(missing) - 5} more")
    
    return copied, skipped, missing

if __name__ == "__main__":
    copied, skipped, missing = copy_documentation_files()
    print(f"\nSummary: {copied} copied, {skipped} skipped, {len(missing)} missing")
