import json, os, pathlib, datetime, urllib.request
from zoneinfo import ZoneInfo

root = pathlib.Path(__file__).resolve().parents[1]
day = datetime.datetime.now(ZoneInfo('Asia/Seoul')).date().isoformat()
folder = root / 'issues'
folder.mkdir(exist_ok=True)

if (folder / f'{day}.json').exists():
    raise SystemExit('Already published')

old = sorted(folder.glob('????-??-??.json'))
history = [json.loads(p.read_text()) for p in old[-90:]]

prompt = (root / 'editorial.txt').read_text()
prompt += '\n발행일: ' + day
prompt += '\n이전 발행 목차: ' + json.dumps([
    {'date': x['date'], 'sections': [s['title'] for s in x['sections']]}
    for x in history
], ensure_ascii=False)

body = {
    'model': os.environ.get('OPENAI_MODEL', 'gpt-5'),
    'tools': [{'type': 'web_search'}],
    'input': prompt,
    'text': {'format': {'type': 'json_object'}}
}

req = urllib.request.Request(
    'https://api.openai.com/v1/responses',
    data=json.dumps(body).encode(),
    headers={
        'Authorization': 'Bearer ' + os.environ['OPENAI_API_KEY'],
        'Content-Type': 'application/json'
    }
)

with urllib.request.urlopen(req, timeout=600) as r:
    result = json.load(r)

if result.get('status') != 'completed':
    raise RuntimeError('Incomplete generation')

raw = ''.join(
    c['text'] for o in result['output']
    if o['type'] == 'message'
    for c in o['content']
    if c['type'] == 'output_text'
)

x = json.loads(raw)

if (
    x.get('date') != day
    or x.get('verified') is not True
    or [s['id'] for s in x['sections']] != [
        'weather', 'book', 'issue', 'trend', 'lifestyle', 'editor'
    ]
):
    raise RuntimeError('Editorial validation failed')

if not any(
    o['type'] == 'web_search_call'
    and o.get('status') == 'completed'
    for o in result['output']
):
    raise RuntimeError('No completed web search')

for s in x['sections']:
    if not all(
        isinstance(s.get(k), str) and s[k].strip()
        for k in ['name', 'title', 'heading', 'html']
    ):
        raise RuntimeError('Missing content')
    if s['id'] != 'editor' and 'https://' not in s['html']:
        raise RuntimeError('Missing source link')

x['vol'] = f'{len(old)+2:03d}'

(folder / f'{day}.json').write_text(
    json.dumps(x, ensure_ascii=False, indent=2)
)

(folder / 'index.json').write_text(
    json.dumps([
        p.name for p in sorted(
            folder.glob('????-??-??.json'), reverse=True
        )
    ])
)
