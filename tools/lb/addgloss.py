import sys, json
def add(d):
    s = open('lb/gloss_more.py', encoding='utf-8').read()
    i = s.rindex('})')
    body = ''.join('"%s":["%s","%s"],' % (k, v[0].replace('"','\\"'), v[1].replace('"','\\"')) for k, v in d.items() if '"%s":' % k not in s)
    open('lb/gloss_more.py', 'w', encoding='utf-8').write(s[:i] + body + '\n' + s[i:])
