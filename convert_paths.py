#!/usr/bin/env python3
"""
Convert all absolute paths to relative paths in DolphinDB skill files.
"""
import re
from pathlib import Path

# Base paths
SKILLS_DIR = Path("/Users/jzchen/Documents/GitHub/pg-aiguide/skills/dolphindb")

def convert_paths_in_file(file_path):
    """Convert all absolute paths to relative paths in a single file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    
    # Pattern to match file:///Users/jzchen/Documents/GitHub/pg-aiguide/dolphindbdocs/...
    pattern = r'file:///Users/jzchen/Documents/GitHub/pg-aiguide/dolphindbdocs/([^)]+)'
    
    def replace_path(match):
        relative_path = match.group(1)
        return f'./docs/{relative_path}'
    
    # Replace all occurrences
    content = re.sub(pattern, replace_path, content)
    
    # Count changes
    changes = len(re.findall(pattern, original_content))
    
    if changes > 0:
        # Write back
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
    
    return changes

def main():
    """Convert paths in all skill files."""
    skill_files = list(SKILLS_DIR.glob("*.md"))
    
    print(f"Processing {len(skill_files)} skill files...")
    
    total_changes = 0
    files_changed = 0
    
    for skill_file in sorted(skill_files):
        changes = convert_paths_in_file(skill_file)
        if changes > 0:
            print(f"  {skill_file.name}: {changes} paths converted")
            total_changes += changes
            files_changed += 1
    
    print(f"\n✓ Converted {total_changes} paths in {files_changed} files")
    
    # Verify no absolute paths remain
    print("\nVerifying no absolute paths remain...")
    remaining = 0
    for skill_file in skill_files:
        with open(skill_file, 'r', encoding='utf-8') as f:
            content = f.read()
        count = len(re.findall(r'file:///Users/jzchen/Documents/GitHub/pg-aiguide/dolphindbdocs/', content))
        if count > 0:
            print(f"  WARNING: {skill_file.name} still has {count} absolute paths!")
            remaining += count
    
    if remaining == 0:
        print("  ✓ No absolute paths remaining")
    else:
        print(f"  ⚠ {remaining} absolute paths still remain!")
    
    return total_changes, files_changed

if __name__ == "__main__":
    total, files = main()
    print(f"\nSummary: {total} paths converted in {files} files")
