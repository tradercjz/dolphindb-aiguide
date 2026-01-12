#!/usr/bin/env python3
"""
Convert internal skill file references from absolute to relative paths.
"""
import re
from pathlib import Path

SKILLS_DIR = Path("/Users/jzchen/Documents/GitHub/pg-aiguide/skills/dolphindb")

def convert_internal_paths():
    """Convert internal skill file references to relative paths."""
    skill_files = list(SKILLS_DIR.glob("*.md"))
    
    # Pattern for internal skill file references
    pattern = r'file:///Users/jzchen/Documents/GitHub/pg-aiguide/skills/dolphindb/([^)]+\.md)'
    
    total_changes = 0
    files_changed = 0
    
    for skill_file in sorted(skill_files):
        with open(skill_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Replace with relative path
        def replace_internal(match):
            filename = match.group(1)
            return f'./{filename}'
        
        content = re.sub(pattern, replace_internal, content)
        
        changes = len(re.findall(pattern, original_content))
        
        if changes > 0:
            with open(skill_file, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"  {skill_file.name}: {changes} internal paths converted")
            total_changes += changes
            files_changed += 1
    
    print(f"\n✓ Converted {total_changes} internal paths in {files_changed} files")
    
    # Verify
    print("\nVerifying...")
    remaining = 0
    for skill_file in skill_files:
        with open(skill_file, 'r', encoding='utf-8') as f:
            content = f.read()
        count = len(re.findall(r'file:///Users/', content))
        if count > 0:
            print(f"  WARNING: {skill_file.name} still has {count} absolute paths")
            remaining += count
    
    if remaining == 0:
        print("  ✓ No absolute paths remaining!")
    else:
        print(f"  ⚠ {remaining} absolute paths still remain")
    
    return total_changes, files_changed

if __name__ == "__main__":
    total, files = convert_internal_paths()
    print(f"\nSummary: {total} internal paths converted in {files} files")
