def discharge_planner(predicted_los):
    """
    Smart discharge decision based on Length of Stay
    """

    if predicted_los <= 3:
        return {
            "decision": "DISCHARGE",
            "risk": "LOW",
            "note": "Patient is stable and ready for discharge."
        }

    elif predicted_los <= 7:
        return {
            "decision": "OBSERVE",
            "risk": "MEDIUM",
            "note": "Patient requires short-term observation."
        }

    else:
        return {
            "decision": "CONTINUE HOSPITALIZATION",
            "risk": "HIGH",
            "note": "Patient needs extended medical care."
        }
