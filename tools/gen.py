# -*- coding: utf-8 -*-
"""Sinh 40 đề (4 chủ đề x 10 đề, khó -> dễ) từ banks.py -> data/exams.js
Chạy: python3 tools/gen.py"""
import os, sys, json, random, re, unicodedata as ud
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import banks as B

NFC = lambda s: ud.normalize('NFC', s)
TONEMARK = {'\u0300': 'huyền', '\u0301': 'sắc', '\u0303': 'ngã', '\u0309': 'hỏi', '\u0323': 'nặng'}
TONE_ORDER = ['ngang', 'huyền', 'hỏi', 'ngã', 'sắc', 'nặng']
ALPHA = [NFC(c) for c in 'a ă â b c d đ e ê g h i k l m n o ô ơ p q r s t u ư v x y'.split()]
INITS = ['ngh', 'ng', 'gh', 'gi', 'kh', 'nh', 'ph', 'th', 'tr', 'ch', 'qu'] + list('bcdđghklmnprstvx')


def strip_tone(s):
    tone, out = 'ngang', ''
    for ch in ud.normalize('NFD', s):
        if ch in TONEMARK:
            tone = TONEMARK[ch]
        else:
            out += ch
    return NFC(out), tone


def vkey(w):
    w = NFC(w.lower())
    base = strip_tone(w)[0]
    return (tuple(ALPHA.index(c) if c in ALPHA else 99 for c in base),
            tuple(TONE_ORDER.index(strip_tone(s)[1]) for s in w.split()))


def initial(syl):
    syl = NFC(syl.lower())
    for i in INITS:
        if syl.startswith(i):
            if i == 'gi' and len(strip_tone(syl)[0]) == 2:  # "gì"
                return 'gi'
            return i
    return ''


class Pool:
    def __init__(self, items, tier=None):
        self.items = list(items)
        self.use = [0] * len(self.items)
        self.tier = [tier(x) for x in self.items] if tier else [2] * len(self.items)

    def take(self, n=1, L=None, filt=None):
        idx = [i for i in range(len(self.items)) if not filt or filt(self.items[i])]
        R.shuffle(idx)
        idx.sort(key=lambda i: (self.use[i], abs(self.tier[i] - L) if L else 0))
        pick = idx[:n]
        assert len(pick) == n, 'pool exhausted'
        for i in pick:
            self.use[i] += 1
        return [self.items[i] for i in pick]

    def one(self, L=None, filt=None):
        return self.take(1, L, filt)[0]


R = random.Random(20261209)


def mix(correct, wrongs):
    o = [correct] + list(wrongs)
    R.shuffle(o)
    return o, o.index(correct)


def shuffled(seq):
    s = list(seq)
    if len(set(map(str, s))) < 2:
        return s
    while True:
        R.shuffle(s)
        if s != list(seq):
            return s


def MC(q, correct, wrongs, ex, **kw):
    opts, a = mix(correct, wrongs)
    d = dict(t='mc', q=q, opts=opts, a=a, ex=ex)
    d.update(kw)
    return d


def MULTI(q, rights, wrongs, ex, **kw):
    opts = list(rights) + list(wrongs)
    R.shuffle(opts)
    d = dict(t='multi', q=q, opts=opts, a=sorted(opts.index(x) for x in rights), ex=ex)
    d.update(kw)
    return d


def ORDER(q, correct, ex, layout='row', **kw):
    d = dict(t='order', q=q, items=shuffled(correct), a=list(correct), layout=layout, ex=ex)
    d.update(kw)
    return d


def chunk(tokens, L):
    n = len(tokens)
    k = n if L == 3 else max(4, round(n * .7)) if L == 2 else max(3, round(n * .45))
    if k >= n:
        return tokens[:]
    cuts = sorted(R.sample(range(1, n), k - 1))
    return [' '.join(tokens[i:j]) for i, j in zip([0] + cuts, cuts + [n])]


def q_quote(s):
    return '“' + s + '”'

# ===================================================================== pools
def sent_tier(s):
    n = len(s.split())
    return 1 if n <= 7 else 2 if n <= 9 else 3


P = {}
P['sent'] = Pool(B.SENTENCES, sent_tier)
LW = [(c, w) for c, ws in B.LETTER_WORDS.items() for w in ws.split('|')]
P['letters'] = Pool(LW, lambda x: 1 if len(x[1].replace(' ', '')) <= 5 else 2 if len(x[1].replace(' ', '')) <= 7 else 3)
IDI = [dict(kind='thành ngữ', text=x.split('|')[0], mean=x.split('|')[1]) for x in B.IDIOMS] + \
      [dict(kind='tục ngữ', text=x.split('|')[0], mean=x.split('|')[1]) for x in B.PROVERBS]
P['idiom'] = Pool(IDI, lambda d: 1 if len(d['text'].split()) <= 4 else 2 if len(d['text'].split()) <= 7 else 3)
P['verse'] = Pool([v.split('|', 1) for v in B.VERSES], lambda v: {'CD': 3, 'DD': 2, 'TH': 1}[v[0]])
P['para'] = Pool([p.split('|') for p in B.PARAGRAPHS], lambda p: 3 if len(p) >= 5 else 1)
P['story'] = Pool([p.split('|') for p in B.STORIES])
P['names'] = Pool(B.NAMES)


def pdiff(c, w):
    cs, ws = c.split(), w.split()
    i = next(k for k, (a, b) in enumerate(zip(cs, ws)) if a != b)
    a, b = NFC(cs[i]), NFC(ws[i])
    p = 0
    while p < min(len(a), len(b)) and a[p] == b[p]:
        p += 1
    s = 0
    while s < min(len(a), len(b)) - p and a[-1 - s] == b[-1 - s]:
        s += 1
    while True:
        pa, pb = a[p:len(a) - s], b[p:len(b) - s]
        if pa and pb:
            break
        if p > 0:
            p -= 1
        else:
            s -= 1
    return dict(i=i, cs=cs, pre=a[:p], pa=pa, pb=pb, suf=a[len(a) - s:])


def pair_rule(c, w):
    d = pdiff(c, w)
    pa, pb = d['pa'].lower(), d['pb'].lower()
    st = {pa, pb}
    if strip_tone(pa)[0] == strip_tone(pb)[0]:
        t = strip_tone(d['pre'] + d['pa'] + d['suf'])[1]
        return 'tone', 'Chú ý dấu thanh: tiếng “%s” mang dấu %s.' % (d['cs'][d['i']], t)
    if st == {'c', 'k'}:
        return 'ck', 'Viết k trước các âm i, e, ê; viết c trước các âm còn lại.'
    if st in ({'g', 'gh'}, {'h', ''}):
        return 'ggh', 'Viết gh trước các âm i, e, ê; viết g trước các âm còn lại.'
    if st == {'ng', 'ngh'} or st == {'g', ''}:
        return 'ngh', 'Viết ngh trước các âm i, e, ê; viết ng trước các âm còn lại.'
    return 'x', 'Chú ý phân biệt %s / %s: “%s” viết với %s.' % (pa, pb, c, pa)


PAIRS = [tuple(x.split('|')) for x in B.PAIRS]
P['pair'] = Pool(PAIRS, lambda p: {'tone': 3, 'ck': 1, 'ggh': 1, 'ngh': 1, 'x': 2}[pair_rule(*p)[0]])
P['ctsent'] = Pool(B.CT_SENT, lambda s: 3 if s.count('[') >= 2 else 1)
P['triple'] = Pool([[t.split('|') for t in x.split(';')] for x in B.CT_TRIPLES])
EMO = [dict(e=x.split('|')[0], n=x.split('|')[1], k=x.split('|')[2]) for x in B.EMOJI]
for d in EMO:
    d['i'] = initial(d['k'])
P['emo'] = Pool(EMO)
GROUPS = [['s', 'x'], ['l', 'n'], ['ch', 'tr'], ['d', 'gi', 'r']]
P['tmpl'] = Pool(B.NAME_TEMPLATES)
P['people'] = Pool(B.PEOPLE)
P['place'] = Pool(B.PLACES)
DEFS = [(k, x.split('|')[0], x.split('|')[1]) for k, v in B.DEFS.items() for x in v]
P['defs'] = Pool(DEFS)
P['w'] = {k: Pool(v.split('|')) for k, v in B.WORDS.items()}
P['count'] = Pool(B.COUNT_SENT)
TYPED = [dict(k=x.split('|')[0], s=x.split('|')[1], subj=x.split('|')[2], pred=x.split('|')[3]) for x in B.TYPED]
P['typed'] = Pool(TYPED)
P['tpara'] = Pool(B.TYPED_PARAS)
P['dlg'] = Pool(B.DIALOGUES)
ANT = [tuple(x.split('-')) for x in B.ANTONYMS]
SYN = [tuple(x.split('-')) for x in B.SYNONYMS]
P['ant'] = Pool(ANT)
P['syn'] = Pool(SYN)
P['riddle'] = Pool([x.split('|') for x in B.RIDDLES])
P['scene'] = Pool([x.split('|') for x in B.SCENES])
READ = []
for x in B.READING:
    p, q, o, a, e = x.split('||')
    READ.append(dict(p=p, q=q, o=o.split(';'), a=int(a), e=e))
P['read'] = Pool(READ)


def syn_cluster(w):
    cl = {w}
    ch = True
    while ch:
        ch = False
        for a, b in SYN:
            if (a in cl) != (b in cl):
                cl |= {a, b}
                ch = True
    return cl

# ===================================================================== SẮP XẾP
def s_words(L, listen=False):
    s = P['sent'].one(L)
    toks = s.rstrip('.').split()
    tiles = chunk(toks, L)
    if listen:
        return ORDER('Nghe và sắp xếp các ô chữ sau thành câu đúng (bấm 🔊 để nghe):', tiles,
                     'Câu đúng: ' + q_quote(s), say=s)
    return ORDER('Sắp xếp các tiếng/từ sau thành câu hoàn chỉnh:', tiles, 'Câu đúng: ' + q_quote(s))


def s_listen(L):
    return s_words(L, True)


def s_typed(L):
    t = P['typed'].one()
    s = t['subj'] + ' ' + t['pred']
    tiles = chunk(s.rstrip('.').split(), L)
    return ORDER('Sắp xếp các từ ngữ sau thành %s:' % B.TYPE_NAME[t['k']], tiles,
                 'Câu đúng: %s. Đây là %s, bộ phận “%s” trả lời câu hỏi %s'
                 % (q_quote(s), B.TYPE_NAME[t['k']], t['pred'].rstrip('.'), B.TYPE_Q[t['k']]))


def s_letters(L):
    cat, w = P['letters'].one(L)
    letters = list(NFC(w.replace(' ', '')))
    return ORDER('Sắp xếp các chữ cái sau để được từ chỉ %s (gồm %d tiếng):' % (cat, len(w.split())),
                 letters, 'Từ đúng là %s.' % q_quote(w), layout='letters')


def s_verse(L):
    tag, text = P['verse'].one(L)
    lines = text.split(' / ')
    name = {'CD': 'câu ca dao', 'DD': 'bài đồng dao', 'TH': 'đoạn thơ'}[tag]
    return ORDER('Sắp xếp các dòng sau để được %s hoàn chỉnh:' % name, lines,
                 'Thứ tự đúng:\n' + '\n'.join(lines), layout='col')


def s_para(L):
    p = P['para'].one(L)
    return ORDER('Sắp xếp các câu sau thành đoạn văn hợp lí:', p, 'Đoạn văn đúng:\n' + ' '.join(p), layout='col')


def s_story(L):
    p = P['story'].one()
    if L == 1:
        p = p[:4]
    return ORDER('Sắp xếp các câu sau theo đúng trình tự câu chuyện:', p,
                 'Trình tự đúng:\n' + ' '.join(p), layout='col')


def s_alpha(L):
    n = {1: 3, 2: 4, 3: 5}[L]
    for _ in range(200):
        if L == 3:
            first = R.choice(sorted({initial(x)[:1] or x[0] for x in B.NAMES}))
            same = [x for x in B.NAMES if x[0] == first]
            if len(same) < 2:
                continue
            names = R.sample(same, 2) + R.sample([x for x in B.NAMES if x[0] != first], n - 2)
        else:
            names = P['names'].take(n)
            if len({vkey(x)[0][0] for x in names}) < n:
                continue
        bases = [strip_tone(x.lower())[0] for x in names]
        if len(set(bases)) == n:
            break
    srt = sorted(names, key=vkey)
    return ORDER('Sắp xếp các tên riêng sau theo đúng thứ tự trong bảng chữ cái:', srt,
                 'Thứ tự đúng: %s.\nSo sánh chữ cái đầu tiên theo bảng chữ cái (a, ă, â, b, c, d, đ, e, ê, g, h, i, k, l, m, n, o, ô, ơ, p, q, r, s, t, u, ư, v, x, y); nếu giống nhau thì so sánh chữ cái tiếp theo.'
                 % ' → '.join(srt))


def s_idiom(L):
    d = P['idiom'].one(L)
    text = d['text'].replace('*', '')
    toks = text.rstrip('.').split()
    tiles = chunk(toks, max(L, 2)) if len(toks) > 6 else toks
    return ORDER('Sắp xếp các tiếng sau thành câu %s đúng:' % d['kind'], tiles,
                 '%s: %s – nghĩa là %s.' % (d['kind'].capitalize(), q_quote(text), d['mean']))

# ===================================================================== CHÍNH TẢ
def c_pick(L):
    c, w = P['pair'].one(L)
    others = P['pair'].take(3 if L > 1 else 2, filt=lambda p: p[0] != c)
    return MC('Từ nào dưới đây viết đúng chính tả?', c, [o[1] for o in others],
              'Từ viết đúng là %s. %s' % (q_quote(c), pair_rule(c, w)[1]))


def c_pick_wrong(L):
    c, w = P['pair'].one(L)
    others = P['pair'].take(3 if L > 1 else 2, filt=lambda p: p[0] != c)
    return MC('Từ nào dưới đây viết SAI chính tả?', w, [o[0] for o in others],
              '%s viết sai, sửa lại là %s. %s' % (q_quote(w), q_quote(c), pair_rule(c, w)[1]))


def c_multi(L):
    ps = P['pair'].take(6, L)
    k = R.choice([2, 3, 4])
    rights = [p[0] for p in ps[:k]]
    wrongs = [p[1] for p in ps[k:]]
    return MULTI('Chọn TẤT CẢ các từ viết đúng chính tả:', rights, wrongs,
                 'Các từ viết đúng: %s.\nCác từ viết sai: %s.' % (', '.join(rights),
                 ', '.join('%s (sửa: %s)' % (p[1], p[0]) for p in ps[k:])))


def c_group(L):
    ps = P['pair'].take(6 if L > 1 else 4, L)
    h = len(ps) // 2
    items = [p[0] for p in ps[:h]] + [p[1] for p in ps[h:]]
    lab = [0] * h + [1] * (len(ps) - h)
    z = list(zip(items, lab))
    R.shuffle(z)
    return dict(t='group', q='Xếp các từ sau vào nhóm thích hợp:', items=[x[0] for x in z],
                groups=['Viết đúng chính tả', 'Viết sai chính tả'], a=[x[1] for x in z],
                ex='Viết đúng: %s.\nViết sai: %s.' % (', '.join(p[0] for p in ps[:h]),
                ', '.join('%s → %s' % (p[1], p[0]) for p in ps[h:])))


def c_fill(L):
    plain = lambda p: re.fullmatch('[a-zđ]+', NFC(p)) is not None
    filt = (lambda p: plain(pdiff(*p)['pa']) and plain(pdiff(*p)['pb'])) if L == 3 else None
    c, w = P['pair'].one(L, filt)
    d = pdiff(c, w)
    cs, i = d['cs'], d['i']
    before = ' '.join(cs[:i]) + (' ' if i else '') + d['pre']
    after = d['suf'] + (' ' + ' '.join(cs[i + 1:]) if i + 1 < len(cs) else '')
    ab = sorted([d['pa'], d['pb']], key=vkey)
    ex = 'Từ đúng là %s. %s' % (q_quote(c), pair_rule(c, w)[1])
    if L == 3:
        return dict(t='fill', q='Điền %s hay %s vào chỗ trống:' % tuple(ab),
                    parts=[before, [d['pa']], after], ex=ex)
    o = [d['pa'], d['pb']]
    R.shuffle(o)
    return dict(t='select', q='Chọn %s hay %s để điền vào chỗ trống:' % tuple(ab),
                parts=[before, dict(o=o, a=[o.index(d['pa'])]), after], ex=ex)


MARK = re.compile(r'\[([^\]|]+)\|([^\]]+)\]')


def c_sent_select(L):
    s = P['ctsent'].one(L)
    toks = MARK.split(s)
    parts, n = [], 0
    for k in range(0, len(toks), 3):
        parts.append(toks[k])
        if k + 1 < len(toks):
            good, bad = toks[k + 1], toks[k + 2]
            if L == 1 and n >= 1:
                parts.append(good)
            else:
                o = [good, bad]
                R.shuffle(o)
                parts.append(dict(o=o, a=[o.index(good)]))
            n += 1
    full = MARK.sub(lambda m: m.group(1), s)
    return dict(t='select', q='Chọn từ viết đúng chính tả để hoàn thành câu:', parts=[p for p in parts if p != ''],
                ex='Câu đúng: ' + q_quote(full))


def words_of(s):
    return [x.strip('.,!?:;“”"') for x in s.split() if x.strip('.,!?:;“”"')]


def c_find_wrong(L):
    for _ in range(50):
        s = P['ctsent'].one(L)
        ms = list(MARK.finditer(s))
        full = MARK.sub(lambda m: m.group(1), s)
        ok = [m for m in ms if m.group(2).lower() not in [x.lower() for x in words_of(full)]]
        if ok:
            break
    m = R.choice(ok)
    wrong_s = s[:m.start()] + m.group(2) + s[m.end():]
    wrong_s = MARK.sub(lambda x: x.group(1), wrong_s)
    cand = [x for x in dict.fromkeys(words_of(wrong_s)) if x.lower() != m.group(2).lower() and len(x) > 1]
    others = R.sample(cand, 3)
    return MC('Từ nào viết SAI chính tả trong câu sau?\n' + q_quote(wrong_s), m.group(2), others,
              'Từ viết sai là %s, sửa lại là %s.\nCâu đúng: %s' % (q_quote(m.group(2)), q_quote(m.group(1)), q_quote(full)))


def c_triple(L):
    t = P['triple'].one()
    left = [x[0] for x in t]
    right = shuffled([x[1] for x in t])
    return dict(t='match', q='Ghép các tiếng ở cột trái với cột phải để được từ viết đúng chính tả:',
                L=left, R=right, a=[right.index(x[1]) for x in t],
                ex='Các từ đúng: ' + ', '.join(' '.join(x) for x in t) + '.')


def emo_opt(d):
    return dict(e=d['e'], n=d['n'])


def c_emoji(L):
    g = R.choice(GROUPS)
    tgt = R.choice(g)
    right = P['emo'].one(filt=lambda d: d['i'] == tgt)
    near = [x for x in EMO if x['i'] in g and x['i'] != tgt]
    R.shuffle(near)
    wr = near[:3]
    if len(wr) < 3:
        wr += R.sample([x for x in EMO if x['i'] != tgt and x not in wr], 3 - len(wr))
    return MC('Hình nào có tên gọi chứa tiếng bắt đầu bằng “%s”?' % tgt, emo_opt(right), [emo_opt(x) for x in wr],
              'Đáp án: %s %s (tiếng “%s” bắt đầu bằng %s). Các hình còn lại: %s.'
              % (right['e'], right['n'], right['k'], tgt, ', '.join('%s %s' % (x['e'], x['n']) for x in wr)), pics=True)


def c_emoji_multi(L):
    g = R.choice(GROUPS)
    tgt = R.choice(g)
    k = R.choice([2, 3])
    rights = P['emo'].take(k, filt=lambda d: d['i'] == tgt)
    pool = [x for x in EMO if x['i'] in g and x['i'] != tgt]
    R.shuffle(pool)
    wr = pool[:6 - k]
    if len(wr) < 6 - k:
        wr += R.sample([x for x in EMO if x['i'] != tgt and x not in wr], 6 - k - len(wr))
    return MULTI('Chọn TẤT CẢ các hình có tên gọi chứa tiếng bắt đầu bằng “%s”:' % tgt,
                 [emo_opt(x) for x in rights], [emo_opt(x) for x in wr],
                 'Các hình đúng: %s.\nCác hình còn lại: %s.' % (', '.join('%s %s' % (x['e'], x['n']) for x in rights),
                                                              ', '.join('%s %s' % (x['e'], x['n']) for x in wr)), pics=True)


BR = re.compile(r'\{([^}]+)\}')


def c_names(L):
    if L == 1 and R.random() < .5:
        p = P['people'].one()
        ws = p.split()
        cands = {' '.join(w.lower() if j == k else w for j, w in enumerate(ws)) for k in range(1, len(ws))}
        cands |= {p.lower(), p.upper() if False else ws[0] + ' ' + ' '.join(x.lower() for x in ws[1:])}
        cands.discard(p)
        wr = R.sample(sorted(cands), 3)
        return MC('Tên người nào dưới đây viết đúng chính tả?', p, wr,
                  'Tên người viết hoa chữ cái đầu của mỗi tiếng: %s.' % q_quote(p))
    s = P['tmpl'].one()
    groups = BR.findall(s)
    correct = BR.sub(lambda m: m.group(1), s)
    cands = set()
    for gi, gname in enumerate(groups):
        ws = gname.split()
        variants = [gname.lower()]
        if len(ws) > 1:
            variants += [ws[0] + ' ' + ' '.join(x.lower() for x in ws[1:]), ws[0].lower() + ' ' + ' '.join(ws[1:])]
        for v in variants:
            k = [0]

            def rep(m):
                r = v if k[0] == gi else m.group(1)
                k[0] += 1
                return r
            cands.add(BR.sub(rep, s))
    cands.discard(correct)
    wr = R.sample(sorted(cands), 3)
    return MC('Câu nào dưới đây viết đúng chính tả tên riêng?', correct, wr,
              'Tên người, tên địa danh phải viết hoa chữ cái đầu của mỗi tiếng: %s.' % ', '.join(groups))


def c_place(L):
    pl = P['place'].one()
    return dict(t='fill', cs=True, q='Viết lại tên tỉnh/thành phố sau cho đúng chính tả: “%s”' % pl.lower(),
                parts=[[pl]], ex='Tên địa danh viết hoa chữ cái đầu mỗi tiếng: %s.' % q_quote(pl))


def defs_label(k):
    return ('vần %s hoặc %s' if k in (('en', 'eng'), ('an', 'ang')) else 'âm đầu %s hoặc %s') % k


def c_defs(L):
    k, w, m = P['defs'].one()
    q = 'Tìm tiếng có %s, có nghĩa là: %s.' % (defs_label(k), m)
    ex = 'Tiếng cần tìm là %s.' % q_quote(w)
    if L == 1:
        others = [x[1] for x in DEFS if x[0] == k and x[1] != w]
        return MC(q, w, R.sample(others, 3), ex)
    return dict(t='fill', q=q, parts=['Đáp án: ', [w]], ex=ex)

# ===================================================================== TỪ VÀ CÂU
def wc_mc(L):
    k = R.choice('shd')
    right = P['w'][k].one()
    wr = [(o, P['w'][o].one()) for o in R.sample([x for x in 'shd' if x != k] * 2, 3)]
    return MC('Từ nào dưới đây là %s?' % B.WORD_LABEL[k].lower(), right, [x[1] for x in wr],
              '%s là %s. Các từ còn lại: %s.' % (q_quote(right), B.WORD_LABEL[k].lower(),
              ', '.join('%s (chỉ %s)' % (x[1], B.WORD_SHORT[x[0]]) for x in wr)))


def wc_multi(L):
    k = R.choice('shd')
    n = R.choice([2, 3])
    rights = P['w'][k].take(n)
    ks = R.sample([x for x in 'shd' if x != k] * 3, 6 - n)
    wr = [w for o in 'shd' if o != k for w in P['w'][o].take(ks.count(o))]
    return MULTI('Chọn TẤT CẢ các %s:' % B.WORD_LABEL[k].lower(), rights, wr,
                 '%s: %s.' % (B.WORD_LABEL[k], ', '.join(rights)))


def wc_group(L):
    ks = 'shd' if L > 1 else R.choice(['sh', 'hd', 'sd'])
    per = 3 if L == 3 else 2
    z = [(w, ks.index(k)) for k in ks for w in P['w'][k].take(per)]
    R.shuffle(z)
    return dict(t='group', q='Xếp các từ sau vào nhóm thích hợp:', items=[x[0] for x in z],
                groups=[B.WORD_LABEL[k] for k in ks], a=[x[1] for x in z],
                ex='\n'.join('%s: %s.' % (B.WORD_LABEL[k], ', '.join(x[0] for x in z if x[1] == i)) for i, k in enumerate(ks)))


CM = re.compile(r'\[(h|d):([^\]]+)\]')


def count_q(L):
    s = P['count'].one()
    plain = CM.sub(lambda m: m.group(2), s)
    marks = CM.findall(s)
    k = R.choice(sorted({m[0] for m in marks}))
    ws = [m[1] for m in marks if m[0] == k]
    n = len(ws)
    opts = [str(x) for x in range(1, max(4, n) + 1)][:4] if n <= 4 else [str(n - 2), str(n - 1), str(n), str(n + 1)]
    return MC('Câu sau có bao nhiêu %s?\n%s' % (B.WORD_LABEL[k].lower(), q_quote(plain)), str(n),
              [o for o in opts if o != str(n)][:3], 'Có %d %s: %s.' % (n, B.WORD_LABEL[k].lower(), ', '.join(ws)))


def count_pick(L):
    s = P['count'].one(filt=lambda s: len({m[0] for m in CM.findall(s)}) == 2)
    plain = CM.sub(lambda m: m.group(2), s)
    marks = list(dict.fromkeys(CM.findall(s)))
    k = R.choice('hd')
    rights = list(dict.fromkeys(m[1] for m in marks if m[0] == k))
    wr = list(dict.fromkeys(m[1] for m in marks if m[0] != k and m[1] not in rights))
    return MULTI('Trong câu sau, chọn TẤT CẢ các %s:\n%s' % (B.WORD_LABEL[k].lower(), q_quote(plain)), rights, wr,
                 '%s: %s.\nCác từ còn lại chỉ %s: %s.' % (B.WORD_LABEL[k], ', '.join(rights),
                 B.WORD_SHORT['d' if k == 'h' else 'h'], ', '.join(wr)))


TYPE_OPTS = ['Câu giới thiệu', 'Câu nêu hoạt động', 'Câu nêu đặc điểm']


def typed_kind(L):
    t = P['typed'].one()
    s = t['subj'] + ' ' + t['pred']
    right = TYPE_OPTS['ghd'.index(t['k'])]
    return MC('Câu %s thuộc kiểu câu nào?' % q_quote(s), right, [x for x in TYPE_OPTS if x != right],
              'Bộ phận “%s” trả lời câu hỏi %s nên đây là %s.' % (t['pred'].rstrip('.'), B.TYPE_Q[t['k']], B.TYPE_NAME[t['k']]))


SUBJ_Q = {'p': 'Ai?', 'a': 'Con gì?', 't': 'Cái gì?', 'n': 'Cái gì?'}


def typed_q(L):
    t = P['typed'].one()
    if R.random() < .6:
        q = 'Bộ phận in đậm trong câu sau trả lời cho câu hỏi nào?\n%s **%s**' % (t['subj'], t['pred'])
        right = B.TYPE_Q[t['k']]
        ex = 'Bộ phận “%s” cho biết %s nên trả lời câu hỏi %s' % (t['pred'].rstrip('.'),
             {'g': 'chủ thể là gì', 'h': 'hoạt động', 'd': 'đặc điểm'}[t['k']], right)
    else:
        q = 'Bộ phận in đậm trong câu sau trả lời cho câu hỏi nào?\n**%s** %s' % (t['subj'], t['pred'])
        right = SUBJ_Q[t['s']]
        ex = 'Bộ phận “%s” chỉ %s nên trả lời câu hỏi %s' % (t['subj'], {'p': 'người', 'a': 'con vật', 't': 'đồ vật', 'n': 'sự vật'}[t['s']], right)
    pool = [x for x in ['Ai?', 'Con gì?', 'Cái gì?', 'Là gì?', 'Làm gì?', 'Thế nào?'] if x != right]
    if right in ('Ai?', 'Con gì?', 'Cái gì?'):
        pool = [x for x in pool if x not in ('Ai?', 'Con gì?', 'Cái gì?')] + [x for x in ('Ai?', 'Con gì?', 'Cái gì?') if x != right][:0]
    return MC(q, right, R.sample(pool, 3), ex)


def typed_match(L):
    for _ in range(100):
        ts = [P['typed'].one(filt=lambda t, k=k: t['k'] == k) for k in 'ghd']
        if len({t['s'] if t['s'] != 't' else 'n' for t in ts}) == 3:
            break
    R.shuffle(ts)
    right = shuffled([t['pred'] for t in ts])
    return dict(t='match', q='Nối để tạo thành câu hoàn chỉnh:', L=[t['subj'] for t in ts], R=right,
                a=[right.index(t['pred']) for t in ts],
                ex='Các câu đúng:\n' + '\n'.join('%s %s' % (t['subj'], t['pred']) for t in ts))


TP = re.compile(r'([^\[]+)\[(g|h|d)\]')


def typed_para(L):
    p = P['tpara'].one()
    ss = [(m.group(1).strip(), m.group(2)) for m in TP.finditer(p)]
    plain = ' '.join(x[0] for x in ss)
    exl = '\n'.join('%s → %s' % (x[0], B.TYPE_NAME[x[1]]) for x in ss)
    v = R.random()
    if L == 3 and v < .5:
        return dict(t='group', q='Xếp các câu trong đoạn văn vào nhóm thích hợp:', items=[x[0] for x in ss],
                    groups=TYPE_OPTS, a=['ghd'.index(x[1]) for x in ss], ex=exl)
    if v < .75:
        k = R.choice(sorted({x[1] for x in ss}))
        n = sum(1 for x in ss if x[1] == k)
        return MC('Đoạn văn sau có mấy %s?' % B.TYPE_NAME[k], str(n), [str(x) for x in range(1, 5) if x != n][:3],
                  exl, passage=plain)
    right = next(x[0] for x in ss if x[1] == 'g')
    return MC('Câu nào trong đoạn văn là câu giới thiệu?', right, [x[0] for x in ss if x[1] != 'g'][:3], exl, passage=plain)


PUNCT = [',', '.', '?', '!', ':']


def punct(L):
    d = P['dlg'].one()
    toks = re.split(r'\{(.)\}', d)
    nb = (len(toks) - 1) // 2
    ask = set(range(nb)) if L == 3 else set(R.sample(range(nb), min(nb, 5 if L == 2 else 3)))
    parts = []
    for k in range(0, len(toks), 2):
        parts.append(toks[k])
        if k + 1 < len(toks):
            g = toks[k + 1]
            if (k // 2) in ask:
                acc = [PUNCT.index(g)] + ([PUNCT.index('!' if g == '.' else '.')] if g in '.!' else [])
                parts.append(dict(o=PUNCT, a=acc))
            else:
                parts.append(g)
    full = re.sub(r'\{(.)\}', r'\1', d)
    merged = []
    for p in parts:
        if isinstance(p, str) and merged and isinstance(merged[-1], str):
            merged[-1] += p
        else:
            merged.append(p)
    return dict(t='select', q='Chọn dấu câu thích hợp điền vào mỗi ô trống:', parts=[p for p in merged if p != ''],
                ex='Đoạn văn đúng:\n' + full + '\n(Cuối câu kể dùng dấu chấm, câu hỏi dùng dấu chấm hỏi, câu bộc lộ cảm xúc dùng dấu chấm than; trước lời nói của nhân vật dùng dấu hai chấm.)')


def ant_mc(L, syn=False):
    pairs = SYN if syn else ANT
    a, b = P['syn' if syn else 'ant'].one()
    if R.random() < .5:
        a, b = b, a
    ban = syn_cluster(a) | syn_cluster(b) if syn else {a, b}
    pool = [w for p in (ANT + SYN) for w in p if w not in ban]
    wr = R.sample(sorted(set(pool)), 3)
    rel = 'cùng nghĩa (gần nghĩa)' if syn else 'trái nghĩa'
    return MC('Từ nào %s với từ %s?' % (rel, q_quote(a)), b, wr, '%s và %s là hai từ %s.' % (q_quote(a), q_quote(b), rel))


def syn_mc(L):
    return ant_mc(L, True)


def ant_match(L):
    ps = P['ant'].take(4 if L > 1 else 3)
    right = shuffled([p[1] for p in ps])
    return dict(t='match', q='Nối mỗi từ ở cột trái với từ trái nghĩa ở cột phải:', L=[p[0] for p in ps], R=right,
                a=[right.index(p[1]) for p in ps], ex='Các cặp từ trái nghĩa: ' + ', '.join('%s – %s' % p for p in ps) + '.')


def idiom_fill(L):
    d = P['idiom'].one(L)
    m = re.search(r'\*([^*]+)\*', d['text'])
    w = m.group(1)
    full = d['text'].replace('*', '')
    ex = '%s: %s – nghĩa là %s.' % (d['kind'].capitalize(), q_quote(full), d['mean'])
    if L == 3:
        return dict(t='fill', q='Điền từ còn thiếu để hoàn thành câu %s:' % d['kind'],
                    parts=[d['text'][:m.start()], [w], d['text'][m.end():]], ex=ex)
    others = sorted({re.search(r'\*([^*]+)\*', x['text']).group(1) for x in IDI} - {w})
    return MC('Chọn từ thích hợp điền vào chỗ trống trong câu %s:\n%s' % (d['kind'], d['text'][:m.start()] + '……' + d['text'][m.end():]),
              w, R.sample(others, 3), ex)


def idiom_meaning(L):
    d = P['idiom'].one(L)
    full = d['text'].replace('*', '')
    others = R.sample([x['mean'] for x in IDI if x['mean'] != d['mean']], 3)
    return MC('Câu %s %s có nghĩa là gì?' % (d['kind'], q_quote(full)), d['mean'], others,
              '%s nghĩa là %s.' % (q_quote(full), d['mean']))


def riddle(L):
    r, a = P['riddle'].one()
    others = R.sample([x.split('|')[1] for x in B.RIDDLES if x.split('|')[1] != a], 3)
    return MC('Giải câu đố:\n' + r.replace(' / ', '\n'), a, others, 'Đáp án: %s.' % a)


def scene(L):
    e, s = P['scene'].one()
    others = R.sample([x.split('|')[1] for x in B.SCENES if x.split('|')[1] != s], 3)
    return MC('Câu nào phù hợp nhất với bức tranh dưới đây?', s, others, 'Câu phù hợp: ' + q_quote(s), pic=e)


def reading(L):
    d = P['read'].one()
    return MC(d['q'], d['o'][d['a']], [o for i, o in enumerate(d['o']) if i != d['a']], d['e'], passage=d['p'])


# ===================================================================== VĂN HÓA – XÃ HỘI
KNOW = [x.split('|') for x in B.KNOW]
P['know'] = Pool(KNOW)
FOODS = [tuple(x.split('|')) for x in B.FOODS]
P['food'] = Pool(FOODS)
LANDS = [tuple(x.split('|')) for x in B.LANDMARKS]
P['land'] = Pool(LANDS)
REG = [(x.split('|')[0], int(x.split('|')[1])) for x in B.REGIONS]
HER = [tuple(x.split('|')) for x in B.HEROES]
P['hero'] = Pool(HER)
CDP = [tuple(x.split('|')) for x in B.CD_PLACE]
P['cdp'] = Pool(CDP)
CDM = [tuple(x.split('|')) for x in B.CD_MEAN]
P['cdm'] = Pool(CDM)


def know_q(L):
    q, r, w, e = P['know'].one()
    return MC(q, r, w.split(';'), e)


def food_q(L):
    f, pl = P['food'].one()
    if R.random() < .6:
        wr = R.sample(sorted({x[1] for x in FOODS} - {pl}), 3)
        return MC('%s là đặc sản nổi tiếng của địa phương nào?' % f, pl, wr, '%s là đặc sản nổi tiếng của %s.' % (f, pl))
    wr = R.sample([x[0] for x in FOODS if x[1] != pl], 3)
    return MC('Đặc sản nào nổi tiếng của %s?' % pl, f, wr, '%s là đặc sản nổi tiếng của %s.' % (f, pl))


def land_q(L):
    n, pl = P['land'].one()
    if R.random() < .6:
        wr = R.sample(sorted({x[1] for x in LANDS} - {pl}), 3)
        return MC('%s ở địa phương nào?' % n, pl, wr, '%s ở %s.' % (n, pl))
    wr = R.sample([x[0] for x in LANDS if x[1] != pl], 3)
    return MC('Danh lam thắng cảnh, di tích nào ở %s?' % pl, n, wr, '%s ở %s.' % (n, pl))


def region_group(L):
    per = 2 if L > 1 else 1
    z = [x for g in range(3) for x in R.sample([y for y in REG if y[1] == g], per + (1 if L == 3 else 0))]
    R.shuffle(z)
    return dict(t='group', q='Xếp các địa phương sau vào đúng miền:', items=[x[0] for x in z], groups=B.REGION_NAMES,
                a=[x[1] for x in z], ex='\n'.join('%s: %s.' % (g, ', '.join(x[0] for x in z if x[1] == i)) for i, g in enumerate(B.REGION_NAMES)))


def env_group(L):
    n = 3 if L > 1 else 2
    z = [(x, 0) for x in R.sample(B.LIVE_LAND, n)] + [(x, 1) for x in R.sample(B.LIVE_WATER, n)]
    R.shuffle(z)
    return dict(t='group', q='Xếp các con vật sau theo nơi sống:', items=[x[0] for x in z], groups=['Sống trên cạn', 'Sống dưới nước'],
                a=[x[1] for x in z], ex='Sống trên cạn: %s.\nSống dưới nước: %s.' % (', '.join(x[0] for x in z if x[1] == 0), ', '.join(x[0] for x in z if x[1] == 1)))


def hero_q(L):
    n, d = P['hero'].one()
    if R.random() < .7:
        wr = R.sample([x[0] for x in HER if x[0] != n], 3)
        return MC('Ai là người %s?' % d, n, wr, '%s là người %s.' % (n, d))
    wr = R.sample([x[1] for x in HER if x[0] != n], 3)
    return MC('%s là người như thế nào trong lịch sử, truyền thuyết?' % n, d, wr, '%s là người %s.' % (n, d))


def hero_match(L):
    hs = P['hero'].take(3)
    right = shuffled([h[1] for h in hs])
    return dict(t='match', q='Nối tên anh hùng với việc làm, chiến công tương ứng:', L=[h[0] for h in hs], R=right,
                a=[right.index(h[1]) for h in hs], ex='\n'.join('%s: %s.' % h for h in hs))


def cd_place(L):
    t, pl = P['cdp'].one()
    wr = R.sample(sorted({x[1] for x in CDP} - {pl}), 3)
    return MC('Câu ca dao sau nói về địa phương nào?\n%s' % t.replace(' / ', '\n'), pl, wr, 'Câu ca dao nói về %s.' % pl)


def cd_mean(L):
    g, t, m = P['cdm'].one()
    wr = R.sample([x[2] for x in CDM if x[0] != g], 3)
    return MC('Câu ca dao sau khuyên (hoặc ca ngợi) điều gì?\n%s' % t.replace(' / ', '\n'), m, wr, 'Câu ca dao %s.' % m)


# ===================================================================== ÂM ĐẦU
AD_GRP = [['ch', 'tr'], ['s', 'x'], ['d', 'gi', 'r'], ['l', 'n'], ['c', 'k'], ['g', 'gh'], ['ng', 'ngh']]
AD_OF = {i: g for g in AD_GRP for i in g}
AD_RULE = {'c': 'Viết k trước các âm i, e, ê; viết c trước các âm còn lại.',
           'g': 'Viết gh trước các âm i, e, ê; viết g trước các âm còn lại.',
           'ng': 'Viết ngh trước các âm i, e, ê; viết ng trước các âm còn lại.'}
ADM = re.compile(r'\{([^}]+)\}')


def ad_parse(w):
    toks = ADM.split(w)
    marks = [toks[k] for k in range(1, len(toks), 2)]
    return dict(raw=w, toks=toks, marks=marks, g=AD_OF[marks[0].lower()][0],
                full=ADM.sub(lambda m: m.group(1), w))


ADW = [ad_parse(w) for w in B.AD_WORDS]
for d in ADW:
    d['same'] = len({m.lower() for m in d['marks']}) == 1 and all(AD_OF[m.lower()][0] == d['g'] for m in d['marks'])
P['ad'] = Pool(ADW, lambda d: 3 if len(d['marks']) >= 2 or d['g'] == 'd' else 1 if d['g'] in ('c', 'g', 'ng') else 2)
P['adsent'] = Pool(B.AD_SENT, lambda s: 3 if s.count('{') >= 4 else 2 if s.count('{') == 3 else 1)


def case_as(x, ref):
    return x[0].upper() + x[1:] if ref[:1].isupper() else x


def ad_alts(m):
    return [case_as(x, m) for x in AD_OF[m.lower()]]


def ad_build(d, inits):
    t = list(d['toks'])
    for k, v in zip(range(1, len(t), 2), inits):
        t[k] = v
    return ''.join(t)


def ad_blank(d):
    return ''.join('…' if k % 2 else x for k, x in enumerate(d['toks']))


def ad_names(marks):
    gs = []
    for m in marks:
        g = AD_OF[m.lower()]
        if g not in gs:
            gs.append(g)
    return ' và '.join('/'.join(g) for g in gs)


def ad_hint(d):
    tip = ' '.join(dict.fromkeys(AD_RULE[AD_OF[m.lower()][0]] for m in d['marks'] if AD_OF[m.lower()][0] in AD_RULE))
    return 'Viết đúng: %s. %s' % (q_quote(d['full']), tip or 'Chú ý phân biệt âm đầu %s.' % ad_names(d['marks']))


def ad_combos(d):
    import itertools
    return [list(c) for c in itertools.product(*[ad_alts(m) for m in d['marks']])]


def ad_wrongword(d):
    c = [x for x in ad_combos(d) if x != d['marks']]
    return ad_build(d, R.choice(c))


def ad_choose(L):
    d = P['ad'].one(L)
    combos = [c for c in ad_combos(d) if c != d['marks']]
    R.shuffle(combos)
    combos = combos[:3]
    opt = lambda c: ' – '.join(c)
    hint = ad_hint(d)
    return MC('Chọn âm đầu thích hợp điền vào chỗ trống:\n%s' % ad_blank(d), opt(d['marks']),
              [opt(c) for c in combos], hint)


def ad_pick(L):
    d = P['ad'].one(L, (lambda x: len(x['marks']) >= 2) if L == 3 else None)
    if L == 3:
        wr = [ad_build(d, c) for c in ad_combos(d) if c != d['marks']]
        R.shuffle(wr)
        wr = wr[:3]
    else:
        oth = P['ad'].take(3, filt=lambda x: x['full'] != d['full'] and (x['g'] == d['g'] or L == 1))
        wr = [ad_wrongword(o) for o in oth]
    return MC('Từ nào dưới đây viết đúng chính tả?', d['full'], wr, ad_hint(d))


def ad_wrong(L):
    d = P['ad'].one(L)
    bad = ad_wrongword(d)
    oth = P['ad'].take(3, filt=lambda x: x['full'] != d['full'] and (x['g'] == d['g'] or L == 1))
    return MC('Từ nào dưới đây viết SAI chính tả?', bad, [o['full'] for o in oth],
              '%s viết sai, sửa lại là %s. %s' % (q_quote(bad), q_quote(d['full']), ad_hint(d).split('. ', 1)[1]))


def ad_multi(L):
    g = R.choice(['ch', 's', 'd', 'l']) if L > 1 else None
    ws = P['ad'].take(6, L, filt=lambda x: x['g'] == g if g else True)
    k = R.choice([2, 3, 4])
    rights = [w['full'] for w in ws[:k]]
    bads = [(ad_wrongword(w), w['full']) for w in ws[k:]]
    return MULTI('Chọn TẤT CẢ các từ viết đúng chính tả:', rights, [b[0] for b in bads],
                 'Các từ viết đúng: %s.\nCác từ viết sai: %s.' % (', '.join(rights),
                 ', '.join('%s (sửa: %s)' % b for b in bads)))


def ad_group(L):
    g = R.choice(['ch', 's', 'd', 'l', 'c', 'g', 'ng'] if L < 3 else ['ch', 's', 'd', 'l'])
    labels = AD_OF[g]
    n = 6 if L > 1 else 4
    ws = P['ad'].take(n, L, filt=lambda x: x['same'] and x['g'] == g)
    for _ in range(20):
        if len({w['marks'][0].lower() for w in ws}) >= min(2, len(labels)):
            break
        ws = P['ad'].take(n, L, filt=lambda x: x['same'] and x['g'] == g)
    return dict(t='group', q='Điền âm đầu vào chỗ trống rồi xếp các từ vào nhóm thích hợp:',
                items=[ad_blank(w) for w in ws], groups=['Điền ' + x for x in labels],
                a=[labels.index(w['marks'][0].lower()) for w in ws],
                ex='\n'.join('Điền %s: %s.' % (x, ', '.join(w['full'] for w in ws if w['marks'][0].lower() == x) or '(không có)')
                             for x in labels))


def ad_fill(L):
    d = P['ad'].one(L, lambda x: x['g'] != 'ng')
    parts = []
    for k, x in enumerate(d['toks']):
        parts.append([x] if k % 2 else x)
    gs = ' và '.join(', '.join(g[:-1]) + ' hoặc ' + g[-1] for g in dict.fromkeys(tuple(AD_OF[m.lower()]) for m in d['marks']))
    return dict(t='fill', q='Điền %s vào chỗ trống:' % gs, parts=[p for p in parts if p != ''], ex=ad_hint(d))


def ad_sent(L):
    s = P['adsent'].one(L)
    toks = ADM.split(s)
    marks = [toks[k] for k in range(1, len(toks), 2)]
    full = ADM.sub(lambda m: m.group(1), s)
    typed = L == 3
    parts = []
    for k, x in enumerate(toks):
        if k % 2 == 0:
            parts.append(x)
        elif typed:
            parts.append([x])
        else:
            o = ad_alts(x)
            R.shuffle(o)
            parts.append(dict(o=o, a=[o.index(x)]))
    tip = ' '.join(dict.fromkeys(AD_RULE[AD_OF[m.lower()][0]] for m in marks if AD_OF[m.lower()][0] in AD_RULE))
    q = ('Điền âm đầu %s vào chỗ trống để hoàn thành câu:' if typed else 'Chọn âm đầu %s thích hợp cho mỗi chỗ trống:') % ad_names(marks)
    return dict(t='fill' if typed else 'select', q=q, parts=[p for p in parts if p != ''],
                ex=('Câu đúng: %s. ' % q_quote(full.rstrip('.')) + tip).strip())


# ===================================================================== THI HƯƠNG – bám sát đề gốc (30 câu)
import huong_b as HB
for _k in ['H1', 'H2', 'H3', 'H4', 'H5', 'H6', 'H7', 'H9', 'H10', 'H12', 'H13', 'H14', 'H16', 'H17', 'H19', 'H21', 'H24', 'H27', 'H29', 'H30']:
    P[_k] = Pool(getattr(HB, _k))
H30SET = {NFC(x.replace('|', ' ').lower()) for it in HB.H30 for x in it.split(';')}
OKI = lambda x: NFC(x['text'].replace('*', '').rstrip('.').lower()) not in H30SET
SEASONS = ['mùa xuân', 'mùa hạ', 'mùa thu', 'mùa đông']
CBR = re.compile(r'\{([^}]+)\}')


def _match(q, pairs, ex):
    left = [p[0] for p in pairs]
    right = shuffled([p[1] for p in pairs])
    return dict(t='match', q=q, L=left, R=right, a=[right.index(p[1]) for p in pairs], ex=ex)


def _brace_parts(text):
    toks = CBR.split(text)
    return [([t] if k % 2 else t) for k, t in enumerate(toks) if t != '']


def hb01(L):
    p, q, r, w = P['H1'].one().split('||')
    return MC(q, r, w.split(';'), 'Đáp án đúng: %s.' % r, passage=p)


def hb02(L):
    r, w = P['H2'].one().split('|')
    return MC('Từ nào dưới đây là từ ngữ chỉ sự vật?', r, w.split(';'),
              '%s là từ ngữ chỉ sự vật. Các từ %s là từ ngữ chỉ hoạt động.' % (q_quote(r), ', '.join(w.split(';'))))


def hb03(L):
    t, r, w = P['H3'].one().split('|')
    a, b = r.split(' - ')
    full = t.replace('(…)', a, 1).replace('(…)', b, 1)
    return MC('Chọn các từ ngữ chỉ hoạt động thích hợp lần lượt điền vào chỗ trống trong câu văn sau:\n' + t,
              r, w.split(';'), 'Câu đúng: ' + q_quote(full))


def hb04(L):
    r, w = P['H4'].one().split('|')
    return MC('Từ nào dưới đây là từ ngữ chỉ hoạt động?', r, w.split(';'),
              '%s là từ ngữ chỉ hoạt động. Các từ %s là từ ngữ chỉ sự vật.' % (q_quote(r), ', '.join(w.split(';'))))


def hb05(L):
    pic, r, w = P['H5'].one().split('|')
    return MC('Đáp án nào chỉ gồm các từ ngữ chỉ sự vật có trong bức tranh sau?', r, w.split(';'),
              'Trong tranh có: %s.' % r, pic=pic)


def hb06(L):
    pic, r, w = P['H6'].one().split('|')
    return MC('Đáp án nào chỉ gồm các từ ngữ chỉ hoạt động trong bức tranh sau?', r, w.split(';'),
              'Các hoạt động trong tranh: %s.' % r, pic=pic)


def hb07(L):
    p, m = P['H7'].one().split('|')
    return MC('Đoạn trích dưới đây miêu tả khung cảnh vào mùa nào?', m, [x for x in SEASONS if x != m],
              'Đoạn trích tả cảnh %s.' % m, passage=p)


def hb08(L):
    d = P['idiom'].one(L, lambda x: x['kind'] == 'thành ngữ' and OKI(x))
    full = d['text'].replace('*', '')
    others = R.sample([x['text'].replace('*', '') for x in IDI if x['kind'] == 'thành ngữ' and OKI(x) and x['mean'] != d['mean']], 3)
    return MC('Thành ngữ nào dưới đây có nghĩa là “%s”?' % d['mean'], full, others,
              '%s nghĩa là %s.' % (q_quote(full), d['mean']))


def hb09(L):
    p, q, r, w = P['H9'].one().split('||')
    return MC(q, r, w.split(';'), 'Đáp án đúng: %s.' % r, passage=p)


def _which(item, name):
    xs = item.split('|')
    k, ss = xs[0], xs[1:]
    sents = [x[:-3] for x in ss]
    idx = [i + 1 for i, x in enumerate(ss) if x.endswith('[%s]' % k)]
    assert len(idx) == 2, item
    allp = [(a, b) for a in range(1, 6) for b in range(a + 1, 6) if (a, b) != tuple(idx)]
    f = lambda p: 'câu (%d) và câu (%d)' % p
    passage = ' '.join('(%d) %s' % (i + 1, x) for i, x in enumerate(sents))
    return MC('Những câu nào là %s trong đoạn văn sau?' % name, f(tuple(idx)), [f(p) for p in R.sample(allp, 3)],
              '%s là: %s.' % (name.capitalize(), '; '.join('(%d) %s' % (i, sents[i - 1]) for i in idx)), passage=passage)


def hb10(L):
    return _which(P['H10'].one(), 'câu nêu đặc điểm')


def hb11(L):
    d = P['idiom'].one(L, lambda x: x['kind'] == 'tục ngữ' and OKI(x))
    full = d['text'].replace('*', '')
    others = R.sample([x['text'].replace('*', '') for x in IDI if x['kind'] == 'tục ngữ' and OKI(x) and x['mean'] != d['mean']], 3)
    return MC('Câu tục ngữ nào dưới đây có ý nghĩa: %s?' % d['mean'], full, others,
              '%s – nghĩa là %s.' % (q_quote(full), d['mean']))


def hb12(L):
    return _which(P['H12'].one(), 'câu giới thiệu')


def hb13(L):
    r, a, w = P['H13'].one().split('|')
    return MC('Giải câu đố sau:\n' + r.replace(' / ', '\n'), a, w.split(';'), 'Đáp án: %s.' % a)


def hb14(L):
    pic, r, w = P['H14'].one().split('|')
    return MC('Câu văn nào dưới đây miêu tả đúng bức tranh sau?', r, w.split(';'), 'Câu đúng: ' + q_quote(r), pic=pic)


hb15 = hb14


def hb16(L):
    a, b, w1, w2 = P['H16'].one().split('|')
    parts = _brace_parts(w1) + ['\n'] + _brace_parts(w2)
    full = CBR.sub(lambda m: m.group(1), w1 + ', ' + w2)
    return dict(t='fill', q='Điền “%s” hoặc “%s” thích hợp vào chỗ trống:' % (a, b), parts=parts,
                ex='Các từ đúng: %s.' % full)


def hb17(L):
    pic, a, b, t = P['H17'].one().split('|')
    full = CBR.sub(lambda m: m.group(1), t)
    return dict(t='fill', q='Điền “%s” hoặc “%s” vào chỗ trống để hoàn thành câu văn miêu tả bức tranh sau:' % (a, b),
                parts=_brace_parts(t), pic=pic, ex='Câu đúng: ' + q_quote(full))


hb18 = hb17


def hb19(L):
    d = P['H19'].one()
    toks = re.split(r'\{(.)\}', d)
    parts = []
    for k, t in enumerate(toks):
        if k % 2:
            parts.append([t] + (['!' if t == '.' else '.'] if t in '.!' else []))
        elif t:
            parts.append(t)
    full = re.sub(r'\{(.)\}', r'\1', d)
    return dict(t='fill', q='Điền dấu câu thích hợp vào chỗ trống trong đoạn hội thoại sau:', parts=parts,
                ex='Đoạn hội thoại đúng:\n' + full)


hb20 = hb19


def hb21(L):
    k, t = P['H21'].one().split('|', 1)
    plain = CM.sub(lambda m: m.group(2), t)
    ws = [m[1] for m in CM.findall(t) if m[0] == k]
    lab = B.WORD_LABEL[k].lower().replace('từ ngữ', 'từ')
    return dict(t='fill', q='Điền số thích hợp vào chỗ trống:', parts=[plain + '\nCâu văn trên có ', [str(len(ws))], ' %s.' % lab],
                ex='Có %d %s: %s.' % (len(ws), lab, ', '.join(ws)))


def _idfill(kind):
    d = P['idiom'].one(None, lambda x: x['kind'] == kind and OKI(x))
    m = re.search(r'\*([^*]+)\*', d['text'])
    full = d['text'].replace('*', '')
    return dict(t='fill', q='Điền từ còn thiếu vào chỗ trống để hoàn thành câu %s sau:' % kind,
                parts=[x for x in [d['text'][:m.start()], [m.group(1)], d['text'][m.end():]] if x != ''],
                ex='%s – nghĩa là %s.' % (q_quote(full), d['mean']))


def hb22(L):
    return _idfill('tục ngữ')


def hb23(L):
    return _idfill('thành ngữ')


def hb24(L):
    cat, ws = P['H24'].one().split('|')
    pairs = [tuple(w.split(' ', 1)) for w in ws.split(';')]
    return _match('Hãy ghép hai vế với nhau để tạo thành từ chỉ %s.' % cat, pairs,
                  'Các từ đúng: %s.' % ', '.join(' '.join(p) for p in pairs))


def hb25(L):
    pairs = []
    for k in shuffled('shd'):
        ws = P['w'][k].take(2)
        pairs.append((', '.join(ws), B.WORD_LABEL[k]))
    return _match('Hãy ghép các từ ngữ ở cột bên trái với nhóm thích hợp ở cột bên phải.', pairs,
                  '\n'.join('%s → %s' % p for p in pairs))


hb26 = hb25


def hb27(L):
    pairs = [tuple(x.split('|')) for x in P['H27'].one().split(';')]
    return _match('Hãy ghép hai vế với nhau để tạo thành câu giới thiệu hoàn chỉnh.', pairs,
                  '\n'.join('%s %s' % p for p in pairs))


hb28 = hb27


def hb29(L):
    pairs = [tuple(x.split('|')) for x in P['H29'].one().split(';')]
    return _match('Hãy ghép hai vế với nhau để tạo thành câu nêu đặc điểm hoàn chỉnh.', pairs,
                  '\n'.join('%s %s' % p for p in pairs))


def hb30(L):
    pairs = [tuple(x.split('|')) for x in P['H30'].one().split(';')]
    return _match('Hãy ghép hai vế với nhau để tạo thành thành ngữ hoàn chỉnh.', pairs,
                  'Các thành ngữ: %s.' % ', '.join('%s %s' % p for p in pairs))

# ===================================================================== đề
G = {k: v for k, v in globals().items() if callable(v) and k.split('_')[0] in
     ('s', 'c', 'wc', 'count', 'typed', 'punct', 'ant', 'syn', 'idiom', 'riddle', 'scene', 'reading', 'know', 'food', 'land', 'region', 'env', 'hero', 'cd', 'ad') or re.fullmatch(r'hb\d\d', k)}

BLUE = {
    'huong': ['hb%02d' % i for i in range(1, 31)],
    'chinhta': ('ad_pick ad_pick ad_choose ad_choose ad_choose ad_wrong ad_group ad_group ad_sent ad_sent '
                'ad_sent ad_fill ad_fill ad_multi ad_multi c_pick c_pick_wrong c_sent_select c_sent_select c_find_wrong '
                'c_find_wrong c_fill c_triple c_emoji c_emoji_multi c_group c_names c_place c_defs c_defs').split(),
    'sapxep': ('s_words s_words s_words s_words s_words s_words s_words s_letters s_letters s_letters '
               's_letters s_letters s_verse s_verse s_verse s_para s_para s_para s_story s_story '
               's_alpha s_alpha s_alpha s_idiom s_idiom s_idiom s_listen s_listen s_typed s_typed').split(),
    'tuvacau': ('wc_mc wc_mc wc_mc wc_multi wc_multi wc_group wc_group count_q count_q count_pick '
                'typed_kind typed_kind typed_q typed_q typed_match typed_match typed_para typed_para punct punct '
                'ant_mc ant_mc syn_mc ant_match idiom_fill idiom_fill idiom_meaning riddle scene reading').split(),
    'vanhoa': ('know_q know_q know_q know_q know_q know_q hero_q land_q env_group food_q food_q food_q '
               'land_q land_q land_q region_group region_group hero_q hero_q hero_q hero_match cd_place cd_place '
               'cd_mean cd_mean idiom_fill idiom_fill idiom_meaning idiom_meaning s_verse').split(),
}
TOPICS = [
    dict(id='huong', name='Thi Hương', sub='Kì thi chính · Bài tổng hợp', icon='🏯', main=True,
         desc='Đề tổng hợp đủ các dạng: chính tả, sắp xếp, từ và câu, đọc hiểu, giải đố… giống vòng thi Hương.'),
    dict(id='chinhta', name='Chuyên đề Chính tả', sub='Luyện đề', icon='✍️',
         desc='l/n, s/x, ch/tr, d/r/gi, vần an/ang, en/eng, iêc/iêt, dấu hỏi/ngã, viết hoa tên riêng…'),
    dict(id='sapxep', name='Sắp xếp trật tự', sub='Luyện đề · vòng Sơ khảo', icon='🧩',
         desc='Sắp xếp tiếng thành câu, chữ cái thành từ, dòng thơ, đoạn văn, câu chuyện, thứ tự bảng chữ cái…'),
    dict(id='tuvacau', name='Từ và câu', sub='Luyện đề', icon='📘',
         desc='Từ chỉ sự vật, hoạt động, đặc điểm; câu giới thiệu / nêu hoạt động / nêu đặc điểm; dấu câu; thành ngữ…'),
    dict(id='vanhoa', name='Tự nhiên – Xã hội & Văn hóa', sub='Luyện đề', icon='🌏',
         desc='Thành ngữ, tục ngữ, ca dao; địa danh, đặc sản vùng miền; anh hùng dân tộc; ngày lễ; tự nhiên – xã hội.'),
]
NEX = 5
LEVEL = {3: 'Khó', 2: 'Trung bình', 1: 'Dễ'}


def validate(q):
    t = q['t']
    if t in ('mc', 'multi'):
        keys = [json.dumps(o, ensure_ascii=False) for o in q['opts']]
        assert len(set(keys)) == len(keys), q
    if t == 'mc':
        assert 0 <= q['a'] < len(q['opts'])
    if t == 'order':
        assert sorted(q['items']) == sorted(q['a']) and len(q['a']) > 1, q
    if t == 'match':
        assert len(set(q['R'])) == len(q['R']), q
    if t in ('fill', 'select'):
        assert any(not isinstance(p, str) for p in q['parts']), q


def qkey(q):
    body = q.get('items') or q.get('opts') or q.get('L') or q.get('parts')
    return q['q'] + q.get('passage', '') + q.get('pic', '') + json.dumps(sorted(json.dumps(x, ensure_ascii=False) for x in body), ensure_ascii=False)


CL = {}


def load_banned():
    keys = set()
    for site in ('Trang-Nguyen-Lop2', 'Trang-Nguyen-Lop2-B'):
        p = os.path.join(HERE, '..', '..', site, 'data', 'exams.js')
        t = open(p, encoding='utf-8').read()
        i = t.index('window.EXAMS=') + len('window.EXAMS=')
        E = json.loads(t[i:].strip().rstrip(';'))
        keys |= {qkey(q) for e in E.values() for q in e['qs']}
    return keys


def main():
    banned = load_banned()
    exams, out_topics = {}, []
    clash = 0
    for tp in TOPICS:
        ids = []
        used = set()
        for n in range(1, NEX + 1):
            L = 3 if n <= 4 else 2
            names = list(BLUE[tp['id']])
            if tp['id'] != 'huong':
                R.shuffle(names)
            qs = []
            seen = set()
            for nm in names:
                for _ in range(60):
                    q = G[nm](L)
                    key = qkey(q)
                    if key not in seen and key not in used and key not in banned:
                        break
                else:
                    clash += 1
                    CL[nm] = CL.get(nm, 0) + 1
                seen.add(key)
                used.add(key)
                q['k'] = nm
                validate(q)
                qs.append(q)
            eid = '%s-%d' % (tp['id'], n)
            exams[eid] = dict(id=eid, topic=tp['id'], no=n, level=LEVEL[L], lv=L, minutes=30,
                              title='%s – Đề %d' % (tp['name'], n), qs=qs)
            ids.append(eid)
        out_topics.append(dict(tp, exams=ids))
    path = os.path.join(HERE, '..', 'data', 'exams.js')
    with open(path, 'w', encoding='utf-8') as f:
        f.write('window.TOPICS=' + json.dumps(out_topics, ensure_ascii=False) + ';\n')
        f.write('window.EXAMS=' + json.dumps(exams, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print('trùng với bộ cũ:', clash, sorted(CL.items(), key=lambda x: -x[1]))
    print('OK', len(exams), 'đề,', sum(len(e['qs']) for e in exams.values()), 'câu ->', os.path.normpath(path),
          os.path.getsize(path) // 1024, 'KB')


if __name__ == '__main__':
    main()
