# My Personal Website

Bla bla

## How to Convert Markdown Files into HTML

```bash
cd ./blog/markdown-files/
for i in *.md ; do echo "$i" && pandoc -s $i -o $i.html -c article-style.css --syntax-highlighting=zenburn; done
mv *.html ..
```
