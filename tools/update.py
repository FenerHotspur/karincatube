#!/usr/bin/env python3
"""KarıncaTube: henter de nyeste YouTube-videoer til web-udgaven.

Kører hver nat som GitHub Action. Læser kanallisterne i yt-sources.json,
henter hver YouTube-kanals /videos-side og skriver:
  bake-web.json    – videolister pr. kanal-gruppe (indlæses af index.html)
  tidsmaskine.json – videoer pr. år (1970–2010) til Tidsmaskinen
  yt-cache.json    – mellemlager pr. YouTube-kanal (beholder gamle videoer hvis en side fejler)
Kun standardbiblioteket bruges.
"""
import json, os, re, time, sys, datetime, urllib.request, urllib.parse
LOG = {}

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
HDR = {'User-Agent': UA, 'Accept-Language': 'tr-TR,tr;q=0.9,en;q=0.8', 'Cookie': 'CONSENT=YES+cb; SOCS=CAI'}
EMOJI = re.compile('[\U0001F000-\U0001FFFF☀-➿️]')

def get(url, tries=2):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=HDR)
            with urllib.request.urlopen(req, timeout=20) as r:
                return r.read().decode('utf-8', 'replace')
        except Exception as e:
            if k == tries - 1:
                print('  fejl', url, e, file=sys.stderr)
            time.sleep(2)
    return ''

def parse(html):
    m = re.search(r'var ytInitialData = (\{.*?\});</script>', html, re.S)
    if not m:
        m = re.search(r'window\["ytInitialData"\]\s*=\s*(\{.*?\});\s*(?:window|</script>)', html, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(1))
    except Exception:
        return None

def txt(o):
    if not o: return ''
    if isinstance(o, str): return o
    return o.get('simpleText') or o.get('content') or ''.join(r.get('text', '') for r in o.get('runs', []))

def secs(b):
    b = (b or '').strip()
    if not re.fullmatch(r'\d+(:\d+)+', b): return 0
    t = 0
    for p in b.split(':'): t = t * 60 + int(p)
    return t

def items(d, lim=40):
    out, seen = [], set()
    def walk(o):
        if len(out) >= lim: return
        if isinstance(o, list):
            for x in o: walk(x)
            return
        if not isinstance(o, dict): return
        if 'lockupViewModel' in o:
            v = o['lockupViewModel']
            s = json.dumps(v, ensure_ascii=False)
            if 'lockup' not in LOG: LOG['lockup'] = s[:2500]
            mm = re.search(r'"(?:text|content)": ?"(\d{1,2}(?::\d\d){1,2})"', s)
            if not mm:
                ma = re.search(r'(\d+) (?:hours?|timer?)[, ]+(\d+) (?:minutes?|minutter)|(\d+) (?:minutes?|minutter)', s)
                if ma:
                    h = int(ma.group(1)) if ma.group(1) else 0; m = int(ma.group(2) or ma.group(3) or 0)
                    mm = re.match(r'(.*)', '%d:%02d:00' % (h, m))
            ti = txt(((v.get('metadata') or {}).get('lockupMetadataViewModel') or {}).get('title'))
            cid = v.get('contentId')
            if cid and cid not in seen and not re.search(r'members only|kun for medlemmer', ti, re.I):
                seen.add(cid); out.append([cid, secs(mm.group(1) if mm else ''), ti])
            return
        if 'reelItemRenderer' in o or 'shortsLockupViewModel' in o:
            return
        if 'playlistVideoRenderer' in o:
            p = o['playlistVideoRenderer']
            vid = p.get('videoId')
            if vid and vid not in seen and p.get('isPlayable', True) is not False:
                seen.add(vid)
                try: L = int(p.get('lengthSeconds') or 0)
                except Exception: L = 0
                out.append([vid, L or secs(txt(p.get('lengthText'))), txt(p.get('title'))])
            return
        r = o.get('videoRenderer') or o.get('gridVideoRenderer') or o.get('compactVideoRenderer') or o.get('videoWithContextRenderer')
        if r and r.get('videoId'):
            vid = r['videoId']
            if vid not in seen:
                seen.add(vid)
                L = txt(r.get('lengthText'))
                if not L:
                    mm = re.search(r'"text": ?\{"(?:simpleText|runs)": ?(?:"([^"]+)"|\[\{"text": ?"([^"]+)")', json.dumps(r.get('thumbnailOverlays', [])))
                    L = (mm.group(1) or mm.group(2)) if mm else ''
                out.append([vid, secs(L), txt(r.get('title')) or txt(r.get('headline'))])
            return
        for x in o.values(): walk(x)
    walk(d)
    return out

def clean(t): return EMOJI.sub('', t).strip()

LOKPL = []
LOKQ = {'live': ['İstanbul canlı kamera', 'Istanbul live cam', 'Boğaz canlı', 'Galata kulesi canlı', 'Taksim live cam', 'Türkiye canlı kamera'], 'trafik': []}
LOKLIVE = re.compile(r'istanbul|i̇stanbul|türkiye|turkey|boğaz|bogaz|bosphorus|taksim|galata|kadıköy|kadikoy|üsküdar|izmir|ankara|antalya|trabzon|bodrum', re.I)
LOKTR = re.compile(r'bro\b|bridge|motorvej|motorway|highway|trafik|traffic|road|vej\b|e20|e45|e47|øresund|oresund|storebælt|great belt', re.I)

def lok_parse(d):
    out, seen = [], set()
    def walk(o):
        if len(out) >= 40: return
        if isinstance(o, list):
            for x in o: walk(x)
            return
        if not isinstance(o, dict): return
        v = o.get('videoRenderer') or o.get('lockupViewModel')
        if v:
            vid = v.get('videoId') or v.get('contentId')
            if vid and re.fullmatch(r'[\w-]{11}', vid) and vid not in seen:
                seen.add(vid)
                if 'videoRenderer' in o:
                    ti = txt(v.get('title')); ln = secs(txt(v.get('lengthText')))
                else:
                    ti = txt(((v.get('metadata') or {}).get('lockupMetadataViewModel') or {}).get('title'))
                    mm = re.search(r'"text": ?"(\d+(?::\d\d)+)"', json.dumps(v.get('contentImage') or {}))
                    ln = secs(mm.group(1) if mm else '')
                s = json.dumps(v)
                live = (not ln) and bool(re.search(r'LIVE|live|direkte', s))
                if ti and not re.search(r'members only|kun for medlemmer', ti, re.I):
                    out.append([vid, ln, clean(ti)[:80], live])
            return
        for x in o.values(): walk(x)
    walk(d)
    return out

def lokal(old):
    def srch(q):
        return parse(get('https://www.youtube.com/results?hl=tr&gl=TR&search_query=' + urllib.parse.quote(q)))
    N = {'live': [], 'trafik': [], 'dg': []}
    for k in ('live', 'trafik'):
        seen = set()
        for q in LOKQ[k]:
            d = srch(q)
            if d:
                for x in lok_parse(d):
                    if x[3] and x[0] not in seen and LOKLIVE.search(x[2]) and (k == 'live' or LOKTR.search(x[2])):
                        seen.add(x[0]); N[k].append([x[0], x[2]])
            time.sleep(0.8)
    seen = set()
    for p in LOKPL:
        rx = re.compile(p.replace('Kø', 'K(ø|o|oe)').replace('ø', '(ø|o|oe)'), re.I)
        for q in (p + ' gamle dage', p + ' 1970 film', p + ' historie gamle billeder'):
            d = srch(q); n = 0
            if d:
                for x in lok_parse(d):
                    if n < 5 and x[0] not in seen and 90 <= x[1] <= 5400 and rx.search(x[2]):
                        seen.add(x[0]); N['dg'].append([x[0], x[1], x[2], p]); n += 1
            time.sleep(0.8)
    res = dict(old or {})
    for k in N:
        if N[k]: res[k] = N[k]
    res['t'] = int(time.time())
    LOG['lokal'] = {k: len(N[k]) for k in N}
    return res

def main():
    src = json.load(open('yt-sources.json', encoding='utf-8'))
    try: cache = json.load(open('yt-cache.json', encoding='utf-8'))
    except Exception: cache = {}
    now = int(time.time())
    YTH, YTN, YTMIN, MUS = src['YTH'], src['YTN'], src['YTMIN'], set(src['YTMUS'])
    ok = fail = 0
    for k, handles in YTH.items():
        for h in handles:
            d = parse(get('https://www.youtube.com/' + h + '/videos'))
            if not d:
                fail += 1; LOG.setdefault('fejl_kanal', []).append(h); continue
            mn = YTMIN.get(k) or (90 if h in MUS else 60)
            add = [x for x in items(d) if mn <= x[1] <= 10800][: 12 if k == 'fm' else 8]
            name = YTN.get(h) or urllib.parse.unquote(h[1:])
            add = [[x[0], x[1], clean(x[2])[:70] if h in MUS else name + ': ' + clean(x[2])[:70]] for x in add]
            if add:
                cache[h] = {'t': now, 'i': add}; ok += 1
            else:
                fail += 1; LOG.setdefault('tom_kanal', []).append(h)
            time.sleep(0.8)
    for k, p in src.get('YTPL', {}).items():
        d = parse(get('https://www.youtube.com/playlist?hl=da&list=' + p['id']))
        if not d:
            fail += 1; continue
        L = [[x[0], x[1], clean(x[2])[:80]] for x in items(d, 200) if p.get('min', 0) <= x[1] <= 14400]
        if L:
            cache['PL:' + p['id']] = {'t': now, 'i': L}; ok += 1
        time.sleep(0.8)
    bake = {}
    for k, handles in YTH.items():
        L = []
        for h in handles:
            e = cache.get(h)
            if e and now - e['t'] < 21 * 86400: L.extend(e['i'])
        if L: bake[k] = L
    for k, p in src.get('YTPL', {}).items():
        e = cache.get('PL:' + p['id'])
        if e and now - e['t'] < 21 * 86400: bake[k] = e['i']
    print('kanaler ok', ok, 'fejl', fail)
    LOG['kanaler'] = {'ok': ok, 'fejl': fail}

    # Tidsmaskine: alle år om søndagen (eller hvis de mangler), ellers 6 af de ældste
    try: tm = json.load(open('tidsmaskine.json', encoding='utf-8'))
    except Exception: tm = {}
    meta = cache.get('_tm', {})
    years = list(range(1970, 2011))
    sunday = datetime.datetime.now(datetime.timezone.utc).weekday() == 6
    todo = [y for y in years if str(y) not in tm or sunday]
    if not todo:
        todo = sorted(years, key=lambda y: meta.get(str(y), 0))[:6]
    for y in todo:
        Q = ['eski reklamlar %d' % y, 'trt arşiv %d' % y, 'türkçe pop %d' % y, 'nostalji %d türkiye' % y]
        out, seen = [], set()
        for q in Q:
            html = get('https://www.youtube.com/results?hl=tr&gl=TR&search_query=' + urllib.parse.quote(q))
            d = parse(html)
            if 'search' not in LOG:
                mt = re.search(r'<title>(.*?)</title>', html or '', re.S)
                LOG['search'] = {'q': q, 'bytes': len(html or ''), 'title': (mt.group(1)[:80] if mt else ''), 'has_data': 'ytInitialData' in (html or ''), 'parsed': bool(d)}
                if d:
                    its = items(d, 30); LOG['search']['items'] = len(its); LOG['search']['sample'] = its[:3]
            if not d: continue
            n = 0
            for x in items(d, 30):
                if 60 <= x[1] <= 5400 and x[0] not in seen and n < 6:
                    seen.add(x[0]); out.append([x[0], x[1], clean(x[2])[:90]]); n += 1
            time.sleep(0.8)
        if out:
            tm[str(y)] = out; meta[str(y)] = now
    cache['_tm'] = meta
    print('tidsmaskine år', len(tm))
    LOG['tidsmaskine_aar'] = len(tm); LOG['tid'] = datetime.datetime.now(datetime.timezone.utc).isoformat()

    # ---- Auteur: instruktør-interviews, masterclasses, dokumentarer ----
    try:
        import unicodedata
        here = os.path.dirname(os.path.abspath(__file__))
        AUL = json.load(open(os.path.join(here, 'auteurs.json'), encoding='utf-8'))
        try: au = json.load(open('auteur.json', encoding='utf-8'))
        except Exception: au = {}
        aum = cache.get('_au') or {}
        def nz(t): return ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn').replace('ı', 'i').replace('ł', 'l').replace('ø', 'o').lower()
        BAD = re.compile(r'trailer|full movie|full film|fuld film|reaction|#shorts|ending explained|ranked|tier list|all movies|every movie|box office|scene\b|clip\b|review', re.I)
        GOOD = re.compile(r'interview|masterclass|master class|conversation|documentary|dokumentar|lecture|talk|q&a|essay|on directing|on cinema|on film|in discussion|samtale|press conference|speech', re.I)
        names = sorted([a[0] for a in AUL], key=lambda n: aum.get(n, 0))[:25]
        for n in names:
            parts = nz(n).split(); key = nz(n) if len(parts[-1]) < 5 else parts[-1]
            out, seen = [], set()
            for q in [n + ' director interview', n + ' masterclass documentary on filmmaking', n + ' yönetmen röportaj']:
                d = parse(get('https://www.youtube.com/results?hl=en&search_query=' + urllib.parse.quote(q)))
                if not d: continue
                for x in items(d, 30):
                    ti = clean(x[2])
                    if 240 <= x[1] <= 10800 and x[0] not in seen and key in nz(ti) and not BAD.search(ti) and (x[1] <= 4200 or GOOD.search(ti)):
                        seen.add(x[0]); out.append([x[0], x[1], ti[:80], '', 1 if GOOD.search(ti) else 0])
                time.sleep(0.8)
            out.sort(key=lambda x: -x[4])
            if out:
                au[n] = [x[:4] for x in out[:9]]; aum[n] = now
        cache['_au'] = aum
        if au: json.dump(au, open('auteur.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        LOG['auteur'] = len(au)
    except Exception as e:
        LOG['auteur_fejl'] = str(e)[:200]

    try: bake['_lokal'] = lokal(cache.get('_lokal'))
    except Exception as e: LOG['lokal_fejl'] = str(e)[:200]; bake['_lokal'] = cache.get('_lokal') or {}
    if bake['_lokal']: cache['_lokal'] = bake['_lokal']
    if bake:
        json.dump(bake, open('bake-web.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if tm:
        json.dump(tm, open('tidsmaskine.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'), sort_keys=True)
    json.dump(cache, open('yt-cache.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(LOG, open('update-log.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    main()
