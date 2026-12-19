import re
text = open('search/probe/b4_r0_probe_v2/r0_probe_v2_driver.g', encoding='utf-8').read()
for kw in ['if', 'fi', 'while', 'od', 'for', 'function', 'end']:
    n = len(re.findall(r'\b' + kw + r'\b', text))
    print(kw, n)
