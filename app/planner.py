import re

def _simple_intent_from_text(text):
    t = text.lower()
    if 'summarize' in t or 'summary' in t or 'what are the action items' in t:
        return 'summarize'
    if 'sentiment' in t or 'feeling' in t or 'tone' in t:
        return 'sentiment'
    if 'explain' in t and 'code' in t:
        return 'code_explain'
    if len(text.split()) < 6:
        return None
    return 'summarize'

def plan_intent(extracted_text, explicit_action=None):
    plan = {"steps": [], "requires_followup": False}
    intent = explicit_action or _simple_intent_from_text(extracted_text)
    plan['intent'] = intent
    plan['steps'].append("Detect input type and extract text")
    # If no clear intent -> must ask follow-up (assignment rule)
    if not intent:
        plan['requires_followup'] = True
        plan['follow_up_question'] = "I couldn't detect what you want. Do you want a summary, sentiment, or code explanation?"
        return plan
    # check ambiguous keywords
    candidates = []
    if re.search(r'\bsummariz', extracted_text, re.I):
        candidates.append('summarize')
    if re.search(r'\bsentiment|tone|feeling', extracted_text, re.I):
        candidates.append('sentiment')
    if re.search(r'\bexplain.*code|code.*explain', extracted_text, re.I):
        candidates.append('code_explain')
    if len(candidates) > 1 and explicit_action is None:
        plan['requires_followup'] = True
        plan['follow_up_question'] = "I detected multiple possible tasks: " + ", ".join(candidates) + ". Which one should I perform?"
        return plan
    plan['steps'].append(f"Plan to run task: {intent}")
    return plan