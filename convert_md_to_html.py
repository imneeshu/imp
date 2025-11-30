#!/usr/bin/env python3
"""Convert Markdown files to HTML with MathJax support"""

import re
import os

def escape_html(text):
    """Escape HTML special characters"""
    text = text.replace('&', '&amp;')
    text = text.replace('<', '&lt;')
    text = text.replace('>', '&gt;')
    return text

def md_to_html(md_file, html_file, title, prev_link=None, next_link=None):
    """Convert markdown file to HTML"""
    
    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # HTML template
    html_template = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - Engineering Mathematics 1</title>
    <script src="https://polyfill.io/v3/polyfill.min.js?features=es6"></script>
    <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
    <script>
        window.MathJax = {{
            tex: {{
                inlineMath: [['$', '$'], ['\\\\(', '\\\\)']],
                displayMath: [['$$', '$$'], ['\\\\[', '\\\\]']]
            }}
        }};
    </script>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            line-height: 1.8;
            color: #333;
            background: #f5f5f5;
            padding: 20px;
        }}
        .container {{
            max-width: 900px;
            margin: 0 auto;
            background: white;
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        h1 {{ color: #667eea; margin-bottom: 20px; border-bottom: 3px solid #667eea; padding-bottom: 10px; }}
        h2 {{ color: #495057; margin: 30px 0 15px 0; }}
        h3 {{ color: #667eea; margin: 25px 0 10px 0; }}
        h4 {{ color: #6c757d; margin: 20px 0 10px 0; }}
        p {{ margin: 15px 0; }}
        ul, ol {{ margin: 15px 0 15px 30px; }}
        li {{ margin: 8px 0; }}
        .formula-box {{
            background: #f8f9fa;
            padding: 20px;
            margin: 20px 0;
            border-left: 4px solid #667eea;
            border-radius: 5px;
        }}
        .example-box {{
            background: #e7f3ff;
            padding: 20px;
            margin: 20px 0;
            border-left: 4px solid #2196F3;
            border-radius: 5px;
        }}
        .steps-box {{
            background: #fff3cd;
            padding: 20px;
            margin: 20px 0;
            border-left: 4px solid #ffc107;
            border-radius: 5px;
        }}
        code {{
            background: #f4f4f4;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
        }}
        .nav {{
            text-align: center;
            margin: 30px 0;
            padding: 20px;
            background: #f8f9fa;
            border-radius: 5px;
        }}
        .nav a {{
            color: #667eea;
            text-decoration: none;
            margin: 0 10px;
            padding: 8px 15px;
            border: 2px solid #667eea;
            border-radius: 5px;
            display: inline-block;
        }}
        .nav a:hover {{
            background: #667eea;
            color: white;
        }}
        .MathJax {{ font-size: 1.1em !important; }}
        strong {{ color: #495057; }}
        pre {{
            background: #f4f4f4;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
        }}
    </style>
</head>
<body>
    <div class="container">
        {content}
        {nav}
    </div>
</body>
</html>'''
    
    # Convert markdown to HTML (simple conversion)
    lines = content.split('\n')
    html_lines = []
    in_code = False
    in_list = False
    list_type = None
    
    for line in lines:
        # Code blocks
        if line.strip().startswith('```'):
            if in_code:
                html_lines.append('</pre>')
                in_code = False
            else:
                html_lines.append('<pre><code>')
                in_code = True
            continue
        
        if in_code:
            html_lines.append(escape_html(line) + '\n')
            continue
        
        # Headers
        if line.startswith('#### '):
            html_lines.append(f'<h4>{line[5:]}</h4>')
            continue
        elif line.startswith('### '):
            html_lines.append(f'<h3>{line[4:]}</h3>')
            continue
        elif line.startswith('## '):
            html_lines.append(f'<h2>{line[3:]}</h2>')
            continue
        elif line.startswith('# '):
            html_lines.append(f'<h1>{line[2:]}</h1>')
            continue
        
        # Lists
        if line.strip().startswith('- ') or line.strip().startswith('* '):
            if not in_list or list_type != 'ul':
                if in_list:
                    html_lines.append(f'</{list_type}>')
                html_lines.append('<ul>')
                in_list = True
                list_type = 'ul'
            text = line.strip()[2:].strip()
            html_lines.append(f'<li>{text}</li>')
            continue
        elif re.match(r'^\d+\.\s+', line.strip()):
            if not in_list or list_type != 'ol':
                if in_list:
                    html_lines.append(f'</{list_type}>')
                html_lines.append('<ol>')
                in_list = True
                list_type = 'ol'
            text = re.sub(r'^\d+\.\s+', '', line.strip())
            html_lines.append(f'<li>{text}</li>')
            continue
        else:
            if in_list:
                html_lines.append(f'</{list_type}>')
                in_list = False
                list_type = None
        
        # Regular paragraphs
        if line.strip():
            # Convert **bold** and *italic*
            text = line
            text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
            text = re.sub(r'\*(.+?)\*', r'<em>\1</em>', text)
            # Convert inline code
            text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
            # Convert markdown links to HTML links, and change .md to .html
            text = re.sub(r'\[([^\]]+)\]\(([^)]+\.md)\)', r'<a href="\2">\1</a>', text)
            text = text.replace('.md)', '.html)')
            text = text.replace('.md"', '.html"')
            html_lines.append(f'<p>{text}</p>')
        else:
            html_lines.append('<br>')
    
    if in_list:
        html_lines.append(f'</{list_type}>')
    
    content_html = '\n'.join(html_lines)
    
    # Navigation
    nav = '<div class="nav"><a href="index.html">🏠 Home</a>'
    if prev_link:
        nav += f' <a href="{prev_link}">← Previous</a>'
    if next_link:
        nav += f' <a href="{next_link}">Next →</a>'
    nav += '</div>'
    
    html = html_template.format(title=title, content=content_html, nav=nav)
    
    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f'✅ Created {html_file}')

if __name__ == '__main__':
    files = [
        ('01-Matrices.md', '01-Matrices.html', 'Matrices', None, '02-Partial-Derivatives.html'),
        ('02-Partial-Derivatives.md', '02-Partial-Derivatives.html', 'Partial Derivatives', '01-Matrices.html', '03-Jacobians.html'),
        ('03-Jacobians.md', '03-Jacobians.html', 'Jacobians', '02-Partial-Derivatives.html', '04-Multiple-Integrals.html'),
        ('04-Multiple-Integrals.md', '04-Multiple-Integrals.html', 'Multiple Integrals', '03-Jacobians.html', '05-Vector-Calculus.html'),
        ('05-Vector-Calculus.md', '05-Vector-Calculus.html', 'Vector Calculus', '04-Multiple-Integrals.html', '06-Curve-Tracing.html'),
        ('06-Curve-Tracing.md', '06-Curve-Tracing.html', 'Curve Tracing', '05-Vector-Calculus.html', '07-Maxima-Minima.html'),
        ('07-Maxima-Minima.md', '07-Maxima-Minima.html', 'Maxima & Minima', '06-Curve-Tracing.html', '08-Expected-Questions.html'),
        ('08-Expected-Questions.md', '08-Expected-Questions.html', 'Expected Questions', '07-Maxima-Minima.html', None),
    ]
    
    for md, html, title, prev, next_link in files:
        if os.path.exists(md):
            md_to_html(md, html, title, prev, next_link)
        else:
            print(f'⚠️  {md} not found, skipping')

