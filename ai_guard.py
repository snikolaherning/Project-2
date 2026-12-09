"""Validate a manually obtained AI evidence extraction against supplied source text.

Lexical matching is a guard, not proof that an interpretation is complete or correct.
"""
import json

REQUIRED = {'risk', 'quote', 'source_id'}

def validate_extraction(raw, source_text, source_id):
    if not source_text.strip() or not source_id.strip():
        raise ValueError('A named source and source text are required.')
    try:
        obj = json.loads(raw)
    except (ValueError, TypeError) as exc:
        raise ValueError('AI output must be a JSON object.') from exc
    if not isinstance(obj, dict) or set(obj) != REQUIRED:
        raise ValueError('Expected exactly risk, quote and source_id fields.')
    if any(not isinstance(obj[k], str) or not obj[k].strip() for k in REQUIRED):
        raise ValueError('All fields must be nonempty text.')
    if obj['source_id'] != source_id:
        raise ValueError('Source identifier does not match.')
    if len(obj['quote'].strip()) < 25 or obj['quote'] not in source_text:
        raise ValueError('Quote must be at least 25 characters and match source text exactly.')
    return obj


def evidence_status(raw, source_text, source_id, disposition, reasoning):
    """Fail closed unless a matched extraction and human review are recorded."""
    if not all(isinstance(x,str) and x.strip() for x in (raw,source_text,source_id)):
        return 'HOLD: no validated AI evidence.'
    try:
        validate_extraction(raw,source_text,source_id)
    except ValueError:
        return 'HOLD: AI extraction did not pass the source guard.'
    if disposition == 'material unresolved':
        return 'HOLD: human review identified an unresolved material risk.'
    if disposition != 'not material / resolved' or not isinstance(reasoning,str) or len(reasoning.strip()) < 20:
        return 'HOLD: source evidence requires a documented human review.'
    return 'AI EVIDENCE REVIEWED: no AI-evidence hold; all other mandate and validation gates still apply.'
