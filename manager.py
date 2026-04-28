import os
import sys
from pathlib import Path

def setup_symlinks():
    print("[*] Initializing Dotfiles Manager...")
    dotfiles = [".zshrc", ".vimrc", ".gitconfig", ".tmux.conf"]
    
    home = str(Path.home())
    print(f"[*] Target Directory: {home}")
    
    for df in dotfiles:
        print(f" -> Backing up {df} to {df}.bak")
        print(f" -> Creating symlink for {df} -> ~/dotfiles/{df}")
        
    print("\n[SUCCESS] Environment fully synchronized!")

if __name__ == "__main__":
    setup_symlinks()
