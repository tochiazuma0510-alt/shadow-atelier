import re
text = open('.github/workflows/lrat-recheck.yml', encoding='utf-8').read()
# find each "run: |" block and its indented body (until dedent to <= 6 spaces or EOF)
lines = text.split('\n')
blocks = []
i = 0
while i < len(lines):
    m = re.match(r'^(\s*)run: \|\s*$', lines[i])
    if m:
        indent = len(m.group(1))
        body = []
        j = i + 1
        while j < len(lines):
            line = lines[j]
            if line.strip() == '':
                body.append('')
                j += 1
                continue
            cur_indent = len(line) - len(line.lstrip(' '))
            if cur_indent <= indent:
                break
            body.append(line)
            j += 1
        blocks.append('\n'.join(body))
        i = j
    else:
        i += 1
print("bash run blocks found:", len(blocks))
import subprocess, tempfile, os, textwrap
for idx, b in enumerate(blocks):
    b2 = textwrap.dedent(b)
    p = tempfile.NamedTemporaryFile(suffix='.sh', delete=False, mode='w', encoding='utf-8')
    p.write(b2)
    p.close()
    r = subprocess.run(['bash', '-n', p.name], capture_output=True, text=True)
    status = "OK" if r.returncode == 0 else "FAIL"
    print(f"block {idx}: {status} ({len(b2.splitlines())} lines) {r.stderr.strip()}")
    os.remove(p.name)
