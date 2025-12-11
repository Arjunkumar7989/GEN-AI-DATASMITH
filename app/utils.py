import logging, os
def default_logger():
    logger = logging.getLogger("improved_agent_80plus")
    if not logger.handlers:
        ch = logging.StreamHandler()
        ch.setLevel(logging.INFO)
        logger.addHandler(ch)
        logger.setLevel(logging.INFO)
    return logger

# helper to read env flags
def use_local_llm():
    return os.environ.get('USE_LOCAL_LLM','false').lower() in ['1','true','yes']