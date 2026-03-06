
def should_escalate(context, confidence_score, sentiment_score, intent):

    if confidence_score < 0.6:
        return True,"Low confidence"

    if sentiment_score < -0.5:
        return True,"Customer angry"

    if intent == "service_cancellation":
        return True,"Cancellation request"

    if not context.get("data_complete",True) and confidence_score < 0.8:
        return True,"Incomplete data"

    return False,"Handled by AI"
