# My Personal Website

Bla bla

## How to Convert Markdown Files into HTML

```bash
cd ./blog/markdown-files/
for i in *.md ; do echo "$i" && pandoc -s $i -o $i.html -c article-style.css --include-before-body=../article-nav.html --lua-filter=../heading-links.lua --syntax-highlighting=zenburn; done
mv *.html ..
```
