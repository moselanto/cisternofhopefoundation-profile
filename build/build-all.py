#!/usr/bin/env python3
"""Rebuild everything from build/content.py: index.html, the PDF and the PowerPoint."""
import os, subprocess, sys
B = os.path.dirname(os.path.abspath(__file__))
for s in ("build-html.py", "build-pdf.py", "build-pptx.py"):
    subprocess.run([sys.executable, os.path.join(B, s)], check=True)
