from pathlib import Path
p=Path('catalogo/index.html')
s=p.read_text(encoding='utf-8')
a='<script src="dados-5.js"></script><script>'
assert s.count(a)==1
s=s.replace(a,'<script src="dados-5.js"></script><script src="extras.js"></script><script>')
a='window.catalogoDados4,window.catalogoDados5);'
assert s.count(a)==1
s=s.replace(a,'window.catalogoDados4,window.catalogoDados5,window.catalogoExtras);')
a='106 mensagens para compartilhar'
assert s.count(a)==1
s=s.replace(a,'1306 mensagens para compartilhar')
p.write_text(s,encoding='utf-8')
