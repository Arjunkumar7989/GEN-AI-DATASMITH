import os, json, re
from .utils import default_logger, use_local_llm
logger = default_logger()

# LLM wrapper (OpenAI or Local) - placeholder safe usage
def call_llm(prompt, system="You are a helpful assistant."):
    # Pluggable: set OPENAI_API_KEY env to enable. Or use local LLM when USE_LOCAL_LLM=true
    if use_local_llm():
        # Placeholder local LLM call - replace with your local runtime (Ollama/ llama.cpp)
        # Return a simple echo when local LLM not configured
        return "LOCAL_LLM_PLACEHOLDER: " + prompt[:1000]
    # OpenAI fallback: do not call network from this package; instead provide example response
    api_key = os.environ.get('OPENAI_API_KEY')
    if not api_key:
        # Provide deterministic fallback to ensure evals can run offline
        return "LLM_FALLBACK_SUMMARY: " + prompt[:500]
    # If user configures OPENAI_API_KEY, integrate OpenAI SDK here.
    return "LLM_API_ENABLED_BUT_NOT_CALLED"

def _llm_summarize(text):
    prompt = f"Produce: (1) one-line summary, (2) three bullet points, (3) five-sentence summary. Text:\n\n{text}"
    out = call_llm(prompt)
    # When fallback string returned, parse heuristically
    if out.startswith("LLM_FALLBACK_SUMMARY:"):
        # simple heuristic fallback: compress sentences
        sents = [s.strip() for s in re.split(r'[\n\.]', text) if s.strip()]
        one_line = sents[0][:200] if sents else text[:200]
        bullets = sents[:3]
        five = ' '.join(sents[:5])
        return {"one_line": one_line, "three_bullets": bullets, "five_sentence": five}
    # If real LLM output, attempt to parse JSON-like output (not implemented)
    return {"one_line": out[:200], "three_bullets": [], "five_sentence": out}

def _improved_sentiment(text):
    pos = set(['good','great','happy','positive','success','increase','improved'])
    neg = set(['bad','fail','error','wrong','decrease','problem','issue'])
    words = re.findall(r"\w+", text.lower())
    p = sum(1 for w in words if w in pos)
    n = sum(1 for w in words if w in neg)
    score = (p - n) / max(1, len(words))
    if score > 0.03:
        label = 'positive'
    elif score < -0.03:
        label = 'negative'
    else:
        label = 'neutral'
    return {"label": label, "confidence": round(abs(score),3), "justification": f"pos={p}, neg={n}"}

def _code_explain(text):
    lang = 'unknown'
    if re.search(r'\bdef\s+\w+\(|import\s', text):
        lang = 'python'
    elif re.search(r'\bpublic\s+static\s+void|System.out', text):
        lang = 'java'
    elif re.search(r'function\s+\w+\(|const\s+\w+', text):
        lang = 'javascript'
    # estimate complexity: naive nesting detection
    loops = len(re.findall(r'\bfor\b|\bwhile\b', text))
    complexity = 'O(n)'
    if loops >=2:
        complexity = 'O(n^2) (approx)'
    bugs = []
    if '== None' in text:
        bugs.append("In Python, use 'is None' instead of '== None'.")
    explanation = f"Detected language: {lang}. High-level explanation placeholder."
    return {"language": lang, "time_complexity": complexity, "bugs": bugs, "explanation": explanation}

def execute_plan(plan, text):
    intent = plan.get('intent')
    logger.info(f"Executing intent: {intent}")
    res = {"plan_executed": plan.get('steps',[])}
    if intent == 'summarize':
        res['output'] = _llm_summarize(text)
    elif intent == 'sentiment':
        res['output'] = _improved_sentiment(text)
    elif intent == 'code_explain':
        res['output'] = _code_explain(text)
    else:
        res['error'] = 'Unknown intent'
    return res