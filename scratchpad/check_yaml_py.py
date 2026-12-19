import re, textwrap
text = open('.github/workflows/lrat-recheck.yml', encoding='utf-8').read()
blocks = re.findall(r"python - (?:\"\$BASE_RUN\" )?<<'PY'[^\n]*\n(.*?)\n\s*PY\n", text, re.S)
print("python blocks found:", len(blocks))
import py_compile, tempfile, os
for i, b in enumerate(blocks):
    b = textwrap.dedent(b)
    p = tempfile.NamedTemporaryFile(suffix='.py', delete=False, mode='w', encoding='utf-8')
    p.write(b)
    p.close()
    try:
        py_compile.compile(p.name, doraise=True)
        print(f"block {i}: OK ({len(b.splitlines())} lines)")
    except Exception as e:
        print(f"block {i}: FAIL: {e}")
    os.remove(p.name)
