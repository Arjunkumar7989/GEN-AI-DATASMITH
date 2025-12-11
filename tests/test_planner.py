from app.planner import plan_intent
def test_short_text_requires_followup():
    p = plan_intent("Hi")
    assert p.get('requires_followup') == True

def test_detects_summarize():
    p = plan_intent("Please summarize the meeting notes")
    assert p.get('intent') == 'summarize'