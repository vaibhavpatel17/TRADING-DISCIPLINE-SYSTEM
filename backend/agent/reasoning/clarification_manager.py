from backend.agent.reasoning.request_analyzer import analyze_request
from tools.requirement_validator import validate_requirements


def get_clarification_questions(request):

    # Validate the structured request
    errors = validate_requirements(request)

    # Stop if the request has validation errors
    if errors:
        return errors

    # Retrieve unresolved questions
    questions = request.unresolved_questions

    return questions


# Simulate a trader's request
trader_request = "Build an FVG scalping strategy"

# Analyze the request
analyzed_request = analyze_request(trader_request)

# Validate it and retrieve clarification questions
questions = get_clarification_questions(analyzed_request)

print("Questions for the trader:")

for question in questions:
    print("-", question)