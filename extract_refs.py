#!/usr/bin/env python3
"""
Extract all unique documentation file references from DolphinDB skill files.
"""
import re
import os
from pathlib import Path
from collections import defaultdict

# Base paths
SKILLS_DIR = Path("/Users/jzchen/Documents/GitHub/pg-aiguide/skills/dolphindb")
DOCS_SOURCE = Path("/Users/jzchen/Documents/GitHub/pg-aiguide/dolphindbdocs")

def extract_doc_references(skill_file):
    """Extract all documentation file references from a skill file."""
    with open(skill_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Pattern to match file:///...dolphindbdocs/...
    pattern = r'file:///Users/jzchen/Documents/GitHub/pg-aiguide/dolphindbdocs/([^)]+\.md)'
    matches = re.findall(pattern, content)
    
    return matches

def main():
    # Find all .md files in skills/dolphindb
    skill_files = list(SKILLS_DIR.glob("*.md"))
    
    print(f"Found {len(skill_files)} skill files")
    
    # Extract all references
    all_refs = set()
    refs_by_file = defaultdict(list)
    
    for skill_file in skill_files:
        refs = extract_doc_references(skill_file)
        all_refs.update(refs)
        refs_by_file[skill_file.name] = refs
        print(f"{skill_file.name}: {len(refs)} references")
    
    print(f"\nTotal unique documentation files referenced: {len(all_refs)}")
    
    # Group by directory
    by_dir = defaultdict(list)
    for ref in sorted(all_refs):
        dir_name = ref.split('/')[0] if '/' in ref else 'root'
        by_dir[dir_name].append(ref)
    
    print("\nReferences by directory:")
    for dir_name, files in sorted(by_dir.items()):
        print(f"  {dir_name}: {len(files)} files")
    
    # Write to file for review
    output_file = SKILLS_DIR / "referenced_docs.txt"
    with open(output_file, 'w') as f:
        f.write("# All Referenced Documentation Files\n\n")
        for ref in sorted(all_refs):
            f.write(f"{ref}\n")
        
        f.write("\n\n# By Directory\n\n")
        for dir_name, files in sorted(by_dir.items()):
            f.write(f"\n## {dir_name} ({len(files)} files)\n")
            for file in sorted(files):
                f.write(f"  {file}\n")
    
    print(f"\nWrote reference list to: {output_file}")
    
    # Check which files exist
    missing = []
    for ref in all_refs:
        source_path = DOCS_SOURCE / ref
        if not source_path.exists():
            missing.append(ref)
    
    if missing:
        print(f"\nWARNING: {len(missing)} referenced files not found:")
        for m in missing[:10]:  # Show first 10
            print(f"  {m}")
        if len(missing) > 10:
            print(f"  ... and {len(missing) - 10} more")
    else:
        print("\n✓ All referenced files exist in source")
    
    return all_refs, by_dir

if __name__ == "__main__":
    main()
