"""Strip JATS XML to plain text (tables kept as tab-separated rows). Usage: python3 -I xml2txt.py in.xml out.txt"""
import sys, xml.etree.ElementTree as ET
t = ET.parse(sys.argv[1]).getroot(); out = []
def walk(e):
    tag = e.tag.split('}')[-1]
    if tag == 'tr':
        out.append("\t".join("".join(c.itertext()).strip() for c in e)); return
    if tag in ('p','title','label','caption','article-title','mixed-citation','element-citation'):
        out.append("".join(e.itertext()).strip()); return
    for c in e: walk(c)
walk(t); open(sys.argv[2],'w').write("\n".join(x for x in out if x))
