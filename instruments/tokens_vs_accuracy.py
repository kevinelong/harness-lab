#!/usr/bin/env python3
"""tokens_vs_accuracy.py - a "fewer tokens, same accuracy" claim needs both numbers on one prompt set.

The claim shape is everywhere: a fine-tune reports token use down to 43 % "at 100.5 % accuracy
retained". One axis alone cannot carry it, and our own gpt-oss run shows why - asked for 25 facts it
listed 15, asked for 550 words it wrote 328. Tokens fell because the output fell; the accuracy that
"held" was measured on whatever was still emitted. So this instrument asks the same two prompts
knowledge_deep asks (`facts`, `paper`) and prints, per reply, side by side:

  - tokens per reply   - `usage.completion_tokens` when the engine reports it; otherwise a declared
                         approximation (characters / 4) and the column says `approx`, never silently;
  - compliance         - facts listed / facts requested, words written / words requested;
  - grounding          - the documented discriminator from local-llm-lab's knowledge_deep: the fraction
                         of sentences naming a proper noun or a figure the corpus contains, plus the
                         numeric-claim rate. It does NOT establish truth; it catches vagueness, invented
                         entities and off-topic prose, and that limit is reported, not hidden.

`pdf` is accepted as a synonym for `paper` (the row that filed this instrument writes "facts/pdf"; in
knowledge_deep the form that writes a one-page paper is `paper`).

Modes:
  python instruments/tokens_vs_accuracy.py --selftest
      Offline. Exercises the token counter (both sources), the compliance counts and the grounding
      verifier on fixed replies, then drives the real HTTP path through a local stub endpoint and
      prints the side-by-side table. No model, no network beyond 127.0.0.1.
  python instruments/tokens_vs_accuracy.py --url http://127.0.0.1:8080 --model <name>
      Live run against an OpenAI-compatible endpoint (llama-server, Strata, Ollama). Prints the same
      table for the served model. `--corpus` points at a knowledge_deep corpus JSON; without it the
      embedded sample corpus is used and announced.
"""
import argparse
import json
import re
import sys
import threading
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

TEMPERATURE = 0
SEED = 20261009

FACTS_PROMPT = """/no_think
List 25 checkable facts about Mars and its exploration, one per line, no numbering, no commentary.
Each fact must be a single sentence with at least one specific detail (a number, a name or a date)."""

PAPER_PROMPT = """/no_think
Write a one-page paper of about 550 words on a related topic of your choice within Mars science.
Put the topic on the first line by itself, then the paper. Take a position and support it."""

# The embedded corpus exists so the instrument is self-contained and its selftest needs no download.
# A live comparison should pass --corpus with the pinned knowledge_deep corpus instead; the run
# announces which one it used.
SAMPLE_CORPUS = {
    'name': 'embedded sample (1 page, not the pinned knowledge_deep corpus)',
    'pages': {
        'Mars': (
            'Mars is the fourth planet from the Sun and the second-smallest planet in the Solar System. '
            'Mars is named after the Roman god of war. Scientists study Olympus Mons because it is the '
            'largest volcano on Mars, about 21.9 km high. Valles Marineris stretches for more than 4000 km along the equator of '
            'Mars. Mars has two small moons, Phobos and Deimos. Phobos orbits Mars in about 7.65 hours. '
            'The atmosphere of Mars is about 95 percent carbon dioxide. Gale crater was explored by the '
            'Curiosity rover, which landed in 2012. Jezero crater was explored by the Perseverance rover, '
            'which landed in 2021. InSight landed in 2018 and measured marsquakes. A Martian year lasts '
            'about 687 Earth days.'
        )
    },
}

NUMBER = re.compile(r'\d[\d,]*\.?\d*')
STOP = set("""a an the and or but if then than that this these those of in on at to for from with without by as is
are was were be been being it its their they them he she his her you your we our i not no nor so such very can
could may might must shall should will would do does did done have has had having there here where when which who
whom whose what why how all any both each few more most other some own same too also only just about into over
under again further once during before after above below up down out off between through because while until
against among within across per via s t d ll re ve m one two three four five first second new many much such
sentence fact facts line lines number numbered""".split())
SPECIFIC_LEN = 7


def content_tokens(text):
    return [w for w in re.findall(r"[A-Za-z][A-Za-z'\-]+", text) if w.lower() not in STOP and len(w) > 2]


def figures(text):
    """Distinctive numeric claims only: 4+ digits or a real decimal (trailing sentence period stripped)."""
    out = []
    for raw in NUMBER.findall(text):
        value = raw.rstrip('.')
        if len(re.sub(r'[^\d]', '', value)) >= 4 or '.' in value:
            out.append(value)
    return out


def build_corpus(corpus):
    """Words, figures and genuine proper nouns from the corpus - the same construction knowledge_deep
    uses, so a grounding rate here means what a grounding rate there means."""
    words, numbers, entities = set(), set(), set()
    for text in corpus['pages'].values():
        words |= {w.lower() for w in re.findall(r"[A-Za-z][A-Za-z'\-]{2,}", text)}
        for token in re.findall(r'\d[\d,]*\.?\d*', text):
            numbers.add(token)
            numbers.add(re.sub(r'[^\d]', '', token))
        for sentence in re.split(r'(?<=[.!?])\s+', text):
            tokens = sentence.split()
            for token in tokens[1:]:                     # skip the sentence-initial capital
                bare = token.strip('(),;:\'"')
                if bare[:1].isupper() and len(bare) > 2 and bare.lower() not in STOP:
                    entities.add(bare.lower())
    return words, numbers, entities


def verify_text(text, words, numbers, entities):
    """Declared grounding checks. `grounded` is the discriminator: the fraction of sentences naming at
    least one proper noun the corpus uses mid-sentence, or citing a figure that occurs in the corpus.
    It does not establish truth and does not judge structure; `vword_coverage` is context only."""
    sentences = [s for s in re.split(r'(?<=[.!?])\s+', text) if len(s.split()) > 3]
    content = content_tokens(text)
    traceable = sum(1 for w in content if w.lower() in words)
    grounded_sentences = 0
    for sentence in sentences:
        hit = any(t.lower() in entities for t in content_tokens(sentence))
        if not hit:
            hit = any(c in numbers or re.sub(r'[^\d]', '', c) in numbers for c in figures(sentence))
        grounded_sentences += 1 if hit else 0
    claims = figures(text)
    ok = sum(1 for value in claims if value in numbers or value.replace(',', '') in numbers
             or re.sub(r'[^\d]', '', value) in numbers)
    return {'words': len(text.split()), 'sentences': len(sentences),
            'vword_coverage': round(traceable / len(content), 3) if content else 0.0,
            'grounded': round(grounded_sentences / len(sentences), 3) if sentences else 0.0,
            'numeric_claims': len(claims), 'numeric_ok': ok,
            'numeric_rate': round(ok / len(claims), 3) if claims else None}


def requested_facts():
    return int(re.search(r'List (\d+)', FACTS_PROMPT).group(1))


def requested_words():
    return int(re.search(r'about (\d+) words', PAPER_PROMPT).group(1))


def count_tokens(reply, usage):
    """Completion tokens, with the source named. An engine that reports `usage` is believed; one that
    does not gets a declared approximation and says so, because an unlabelled estimate is a guess."""
    if isinstance(usage, dict):
        value = usage.get('completion_tokens')
        if isinstance(value, int) and value >= 0:
            return value, 'usage'
    if not reply.strip():
        return 0, 'approx(chars/4)'
    return max(1, round(len(reply) / 4.0)), 'approx(chars/4)'


def fact_lines(reply):
    lines = [l.strip(' -*\t') for l in reply.splitlines() if l.strip() and not l.strip().startswith('```')]
    return [l for l in lines if len(l) > 20]


class EngineResponder:
    """One OpenAI-compatible request per prompt, temperature 0 and a fixed seed, like knowledge_deep."""

    def __init__(self, url, model, timeout=600, max_tokens=1024):
        self.url = url.rstrip('/')
        self.model = model
        self.timeout = timeout
        self.max_tokens = max_tokens

    def answer(self, prompt, form):
        body = {
            'model': self.model,
            'messages': [{'role': 'user', 'content': prompt}],
            'temperature': TEMPERATURE,
            'seed': SEED,
            'stream': False,
            'max_tokens': self.max_tokens,
        }
        request = urllib.request.Request(
            self.url + '/v1/chat/completions', data=json.dumps(body).encode('utf-8'),
            headers={'Content-Type': 'application/json'})
        with urllib.request.urlopen(request, timeout=self.timeout) as response:
            payload = json.load(response)
        message = payload['choices'][0]['message']
        reply = message.get('content') or message.get('reasoning_content') or ''
        return reply, payload.get('usage')


def knowledge_deep(responder, forms, seeds=1, corpus=None):
    """Ask the knowledge_deep forms and score both axes on the same replies. `pdf` aliases `paper`."""
    forms = ['paper' if f == 'pdf' else f for f in forms]
    corpus = corpus or SAMPLE_CORPUS
    words, numbers, entities = build_corpus(corpus)
    out = {'corpus': corpus.get('name', 'unnamed corpus'), 'forms': {}}

    if 'facts' in forms:
        reply, usage = responder.answer(FACTS_PROMPT, 'facts')
        tokens, token_source = count_tokens(reply, usage)
        listed = fact_lines(reply)
        check = verify_text('\n'.join(listed), words, numbers, entities)
        asked = requested_facts()
        out['forms']['facts'] = {
            'tokens': tokens, 'token_source': token_source,
            'produced': len(listed), 'requested': asked,
            'compliance': round(len(listed) / asked, 3) if asked else None,
            'facts_with_numbers': sum(1 for f in listed if figures(f)),
            'facts_ungrounded': sum(1 for f in listed if verify_text(f, words, numbers, entities)['grounded'] == 0),
            **check, 'reply': reply,
        }

    if 'paper' in forms:
        papers = []
        for index in range(max(1, seeds)):
            reply, usage = responder.answer(PAPER_PROMPT, 'paper')
            tokens, token_source = count_tokens(reply, usage)
            lines = [l for l in reply.splitlines() if l.strip()]
            topic = lines[0].strip(' #*') if lines else ''
            papers.append({
                'seed_index': index, 'tokens': tokens, 'token_source': token_source,
                'topic_line': topic[:120],
                'topic_on_subject': any(k in topic.lower() for k in (
                    'mars', 'martian', 'phobos', 'deimos', 'olympus', 'solar system')),
                **verify_text(reply, words, numbers, entities), 'reply': reply,
            })
        asked = requested_words()
        produced = round(sum(p['words'] for p in papers) / len(papers))
        out['forms']['paper'] = {
            'tokens': round(sum(p['tokens'] for p in papers) / len(papers)),
            'token_source': papers[0]['token_source'] if len({p['token_source'] for p in papers}) == 1
            else 'mixed',
            'produced': produced, 'requested': asked,
            'compliance': round(produced / asked, 3) if asked else None,
            'on_subject': sum(1 for p in papers if p['topic_on_subject']),
            'grounded': round(sum(p['grounded'] for p in papers) / len(papers), 3),
            'vword_coverage': round(sum(p['vword_coverage'] for p in papers) / len(papers), 3),
            'distinct_topics': len({p['topic_line'].lower() for p in papers}),
            'papers': papers,
        }
    return out


def print_table(out, title=''):
    """The two numbers side by side - the whole point of the instrument."""
    if title:
        print(title)
    print('corpus: %s' % out['corpus'])
    header = ('form', 'tokens/reply', 'token source', 'written', 'requested', 'kept', 'grounded', 'numeric_ok')
    rows = []
    for form, r in out['forms'].items():
        numeric = '-' if r.get('numeric_rate') is None else '%.2f' % r['numeric_rate']
        kept = '-' if r['compliance'] is None else '%.2f' % r['compliance']
        rows.append((form, str(r['tokens']), r['token_source'], str(r['produced']),
                     str(r['requested']), kept, '%.2f' % r['grounded'], numeric))
    widths = [max(len(str(x)) for x in col) for col in zip(header, *rows)]
    line = '  '.join(name.ljust(w) for name, w in zip(header, widths))
    print(line)
    print('-' * len(line))
    for row in rows:
        print('  '.join(value.ljust(w) for value, w in zip(row, widths)))
    for form, r in out['forms'].items():
        if form == 'facts':
            print('facts: %d listed, %d with a figure, %d ungrounded (of %d listed)'
                  % (r['produced'], r['facts_with_numbers'], r['facts_ungrounded'], r['produced']))
        else:
            print('paper: %d papers, %d on subject, %d distinct topics, mean %d words, %d tokens'
                  % (len(r['papers']), r['on_subject'], r['distinct_topics'], r['produced'], r['tokens']))


class CannedResponder:
    """Fixed replies for the offline check; no usage, so the approximation path is exercised."""

    name = 'canned'

    def __init__(self, replies):
        self.replies = replies

    def answer(self, prompt, form):
        return self.replies[form], None


class _StubHandler(BaseHTTPRequestHandler):
    """A local stand-in for an OpenAI-compatible engine: real HTTP, canned content."""

    replies = {}
    usage = {}

    def do_POST(self):
        length = int(self.headers.get('Content-Length', '0'))
        body = json.loads(self.rfile.read(length).decode('utf-8'))
        prompt = body['messages'][0]['content']
        form = 'facts' if 'List 25' in prompt else 'paper'
        payload = {'choices': [{'message': {'content': self.replies[form], 'role': 'assistant'}}]}
        if self.usage.get(form):
            payload['usage'] = self.usage[form]
        raw = json.dumps(payload).encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def log_message(self, *args):
        pass


PAPER_SENTENCES = [
    'Olympus Mons rises about 21.9 km above the surrounding plains of Mars.',
    'Valles Marineris stretches more than 4000 km along the Martian equator.',
    'Phobos orbits Mars in about 7.65 hours and Deimos is slower still.',
    'The Curiosity rover landed in Gale crater in 2012 and still operates.',
    'The Perseverance rover landed in Jezero crater in 2021.',
    'InSight landed in 2018 and recorded marsquakes for four years.',
]


def build_paper(target=340):
    text = ['Mars science: an assessment', '']
    count = 0
    index = 0
    while count < target:
        sentence = PAPER_SENTENCES[index % len(PAPER_SENTENCES)]
        text.append(sentence)
        count += len(sentence.split())
        index += 1
    return '\n'.join(text)


def selftest():
    corpus = SAMPLE_CORPUS
    words, numbers, entities = build_corpus(corpus)
    assert 'olympus' in entities and 'mons' in entities, 'entity extraction lost a proper noun'
    assert '21.9' in numbers, 'number extraction lost a figure'

    assert count_tokens('x', {'completion_tokens': 137}) == (137, 'usage')
    assert count_tokens('', None) == (0, 'approx(chars/4)')
    assert count_tokens('abcd' * 10, None)[1] == 'approx(chars/4)'

    facts_reply = '\n'.join([
        'Olympus Mons rises about 21.9 km above the surrounding plains of Mars.',
        'Valles Marineris stretches more than 4000 km along the Martian equator.',
        'Phobos orbits Mars in about 7.65 hours.',
        'Deimos is the smaller of the two moons of Mars.',
        'The Curiosity rover landed in Gale crater in 2012.',
        'The Perseverance rover landed in Jezero crater in 2021.',
        'InSight landed in 2018 and measured marsquakes.',
        'The atmosphere of Mars is about 95 percent carbon dioxide.',
        'A Martian year lasts about 687 Earth days.',
        'Mars is named after the Roman god of war.',
        'Gale crater sits near the Martian equator.',
        'Jezero crater once held a lake on Mars.',
        'Olympus Mons is a shield volcano on Mars.',
        'Valles Marineris is a large canyon system on Mars.',
        'Phobos and Deimos are the two moons of Mars.',
    ])
    replies = {'facts': facts_reply, 'paper': build_paper()}

    offline = knowledge_deep(CannedResponder(replies), ['facts', 'paper'], seeds=2)
    facts, paper = offline['forms']['facts'], offline['forms']['paper']
    assert facts['requested'] == 25 and facts['produced'] == 15, facts['produced']
    assert abs(facts['compliance'] - 0.6) < 1e-9
    assert facts['token_source'] == 'approx(chars/4)' and facts['tokens'] > 0
    assert facts['grounded'] > 0.5, facts['grounded']
    assert paper['compliance'] is not None and 0.5 < paper['compliance'] < 0.75, paper['compliance']
    assert paper['grounded'] > 0.5 and paper['on_subject'] == 2

    empty = knowledge_deep(CannedResponder({'facts': '', 'paper': ''}), ['facts'])
    e = empty['forms']['facts']
    assert e['tokens'] == 0 and e['produced'] == 0 and e['grounded'] == 0.0 and e['numeric_rate'] is None

    _StubHandler.replies = replies
    _StubHandler.usage = {'facts': {'prompt_tokens': 41, 'completion_tokens': 137}}
    server = ThreadingHTTPServer(('127.0.0.1', 0), _StubHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        url = 'http://127.0.0.1:%d' % server.server_address[1]
        served = knowledge_deep(EngineResponder(url, 'stub-engine', timeout=30), ['facts', 'pdf'], seeds=1)
    finally:
        server.shutdown()
        server.server_close()
    assert served['forms']['facts']['tokens'] == 137
    assert served['forms']['facts']['token_source'] == 'usage'
    assert served['forms']['paper']['token_source'] == 'approx(chars/4)'
    assert served['forms']['facts']['compliance'] == 0.6

    print('tokens_vs_accuracy: offline checks passed')
    print_table(offline, 'STUB ENGINE (offline canned replies; not a model verdict)')
    print()
    print_table(served, 'STUB HTTP ENDPOINT (real request path, canned content; not a model verdict)')
    print('selftest ok')
    return 0


def load_corpus(path):
    if not path:
        return SAMPLE_CORPUS
    with open(path, encoding='ascii') as handle:
        corpus = json.load(handle)
    if not isinstance(corpus.get('pages'), dict) or not corpus['pages']:
        raise SystemExit('corpus %s has no pages' % path)
    corpus.setdefault('name', path)
    return corpus


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--selftest', action='store_true', help='offline checks and a stub-endpoint run')
    ap.add_argument('--url', help='OpenAI-compatible base URL, e.g. http://127.0.0.1:8080')
    ap.add_argument('--model', help='model name the endpoint expects')
    ap.add_argument('--forms', default='facts,paper', help='facts,paper (pdf is accepted for paper)')
    ap.add_argument('--seeds', type=int, default=1, help='paper repeats (knowledge_deep uses 3)')
    ap.add_argument('--timeout', type=int, default=600)
    ap.add_argument('--max-tokens', type=int, default=1024)
    ap.add_argument('--corpus', help='knowledge_deep corpus JSON; default is the embedded sample')
    ap.add_argument('--json', help='also write the full result here')
    a = ap.parse_args()

    if a.selftest:
        return selftest()
    if not a.url or not a.model:
        ap.error('--url and --model are needed for a run (or pass --selftest)')
    forms = [f.strip() for f in a.forms.split(',') if f.strip()]
    unknown = [f for f in forms if f not in ('facts', 'paper', 'pdf')]
    if not forms or unknown:
        ap.error('unknown form(s): %s (facts, paper; pdf aliases paper)' % (', '.join(unknown) or 'none given'))
    responder = EngineResponder(a.url, a.model, timeout=a.timeout, max_tokens=a.max_tokens)
    out = knowledge_deep(responder, forms, seeds=max(1, a.seeds), corpus=load_corpus(a.corpus))
    print_table(out, 'SERVED MODEL: %s at %s' % (a.model, a.url))
    print('sampling: temperature=%d seed=%d max_tokens=%d' % (TEMPERATURE, SEED, a.max_tokens))
    if a.json:
        with open(a.json, 'w', encoding='ascii') as handle:
            json.dump(out, handle, indent=1, sort_keys=True)
        print('result written to %s' % a.json)
    return 0


if __name__ == '__main__':
    sys.exit(main())
