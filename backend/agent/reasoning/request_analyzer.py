from tools.requirement_spec import FeatureCategory, requirementspec


def analyze_request(request_text):

    text = request_text.lower()

    missing_questions = []

    if "btc" not in text and "eth" not in text:
        missing_questions.append("Which trading pair should we use?")
# in text==>checks BTC exists in text
# not in text==>checks whther BTC does not exist in text 
    if "5m" not in text and "15m" not in text:
        missing_questions.append("Which timeframe should we use?")

    if "strategy" in text or "scalping" in text:
        category = FeatureCategory.STRATEGY

    elif "indicator" in text or "rsi" in text:
        category = FeatureCategory.INDICATOR

    elif "dashboard" in text or "dark mode" in text:
        category = FeatureCategory.DASHBOARD

    else:
        category = FeatureCategory.CUSTOM_FEATURE

    request = requirementspec(
        request_id=101,
        category=category,
        objective=request_text,
        unresolved_questions=missing_questions
    )

    return request


result = analyze_request("Build an FVG scalping strategy")

print(result)