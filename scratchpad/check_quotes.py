lines = open('search/probe/b4_r0_probe_v2/r0_probe_v2_driver.g', encoding='utf-8').readlines()
line = lines[560]
bad = []
for i, ch in enumerate(line):
    if ch == '"':
        if i == 0 or line[i - 1] != '\\':
            bad.append(i)
print('unescaped-quote count:', len(bad))
print('unescaped-quote positions:', bad[:20])
print('line length:', len(line))
