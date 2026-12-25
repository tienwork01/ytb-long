PUNCTUATION = ".,:;!?\"“”()…—"


def group_tokens(tokens):
    group = []
    for token in tokens:
        group.append(token)
        if token.whitespace:
            yield group
            group = []
    if group:
        yield group


def collect_words(tokens, offset):
    words = []
    for group in group_tokens(tokens):
        spoken = [token for token in group if token.text.strip(PUNCTUATION) and token.start_ts is not None]
        if spoken:
            text = "".join(token.text for token in group).strip(PUNCTUATION)
            words.append({"text": text, "start": round(offset + spoken[0].start_ts, 4), "end": round(offset + spoken[-1].end_ts, 4)})
    return words
