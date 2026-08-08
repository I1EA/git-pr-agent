import subprocess
import os

def get_git_diff():
    """Get the git diff"""
    try:
        diff = subprocess.check_output(['git', 'diff', '--staged'], text=True)
        return diff
    except subprocess.CalledProcessError:
        return None

def generate_commit_message(diff):
    """Generate a commit message from the diff"""
    if not diff:
        return "Update files"
    
    lines = diff.split('\n')
    added = []
    modified = []
    deleted = []
    
    for line in lines:
        if line.startswith('+') and not line.startswith('+++'):
            added.append(line[1:])
        elif line.startswith('-') and not line.startswith('---'):
            deleted.append(line[1:])
    
    message = []
    if added:
        message.append(f"Added: {', '.join([l[:30] for l in added[:3]])}")
    if modified:
        message.append(f"Modified: {len(modified)} files")
    if deleted:
        message.append(f"Deleted: {len(deleted)} lines")
    
    return " | ".join(message) if message else "Update files"

def main():
    print("Git Commit & PR Agent")
    print("Reading staged changes...\n")
    
    diff = get_git_diff()
    if not diff:
        print("No staged changes found. Run 'git add' first.")
        return
    
    message = generate_commit_message(diff)
    print(f"Suggested commit message: {message}")
    
    confirm = input("Use this message? (y/n): ")
    if confirm.lower() == 'y':
        subprocess.run(['git', 'commit', '-m', message])
        print("Commit created.")
    else:
        print("Cancelled.")

if __name__ == "__main__":
    main()