from app.executor import _improved_sentiment, _code_explain
def test_sentiment_positive():
    out = _improved_sentiment("This is great and good")
    assert out['label'] == 'positive'

def test_code_detect_python():
    txt = "def foo():\n    for i in range(10):\n        pass"
    out = _code_explain(txt)
    assert out['language'] == 'python'