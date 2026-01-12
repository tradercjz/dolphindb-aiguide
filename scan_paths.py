#!/usr/bin/env python3
"""
Comprehensive scan for any remaining absolute paths in skill files.
"""
import re
from pathlib import Path

SKILLS_DIR = Path("/Users/jzchen/Documents/GitHub/pg-aiguide/skills/dolphindb")

def scan_for_absolute_paths():
    """Scan all skill files for any remaining absolute paths."""
    skill_files = list(SKILLS_DIR.glob("*.md"))
    
    # Patterns to check
    patterns = [
        (r'file:///Users/jzchen/Documents/GitHub/pg-aiguide/([^)]+)', 'Full absolute path'),
        (r'file:///Users/([^)]+)', 'Absolute path starting with /Users'),
        (r'/Users/jzchen/Documents/GitHub/pg-aiguide/([^)]+)', 'Absolute filesystem path'),
    ]
    
    issues = []
    
    for skill_file in sorted(skill_files):
        with open(skill_file, 'r', encoding='utf-8') as f:
            content = f.read()
            lines = content.split('\n')
        
        for pattern, description in patterns:
            matches = re.finditer(pattern, content)
            for match in matches:
                # Find line number
                pos = match.start()
                line_num = content[:pos].count('\n') + 1
                line_content = lines[line_num - 1].strip()
                
                issues.append({
                    'file': skill_file.name,
                    'line': line_num,
                    'type': description,
                    'match': match.group(0),
                    'content': line_content[:100]
                })
    
    return issues

def main():
    print("Scanning for absolute paths...")
    issues = scan_for_absolute_paths()
    
    if not issues:
        print("✓ No absolute paths found!")
        return
    
    print(f"\n⚠ Found {len(issues)} absolute path references:\n")
    
    for issue in issues:
        print(f"{issue['file']}:{issue['line']}")
        print(f"  Type: {issue['type']}")
        print(f"  Match: {issue['match']}")
        print(f"  Line: {issue['content']}")
        print()
    
    # Group by file
    by_file = {}
    for issue in issues:
        if issue['file'] not in by_file:
            by_file[issue['file']] = []
        by_file[issue['file']].append(issue)
    
    print("\nSummary by file:")
    for filename, file_issues in sorted(by_file.items()):
        print(f"  {filename}: {len(file_issues)} issues")

if __name__ == "__main__":
    main()
