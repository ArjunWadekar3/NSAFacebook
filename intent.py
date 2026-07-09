import re

# -----------------------------
# Greeting Words
# -----------------------------
GREETINGS = {
    "hi",
    "hii",
    "hiii",
    "hello",
    "hey",
    "good morning",
    "good afternoon",
    "good evening"
}

# -----------------------------
# Hospital Keywords
# -----------------------------
HOSPITAL_KEYWORDS = {
    "hospital",
    "cpr",
    "cpr hospital",
    "kolhapur",
    "government hospital",
    "medical college",
    "doctor",
    "department",
    "emergency",
    "icu",
    "opd",
    "ipd",
    "blood bank",
    "blood",
    "laboratory",
    "lab",
    "radiology",
    "xray",
    "x-ray",
    "ct",
    "ct scan",
    "mri",
    "ultrasound",
    "ambulance",
    "medicine",
    "surgery",
    "orthopedic",
    "ent",
    "eye",
    "dental",
    "skin",
    "gynecology",
    "pediatrics",
    "psychiatry",
    "pharmacy",
    "location",
    "address",
    "contact",
    "phone",
    "email",
    "timing",
    "timings",
    "facility",
    "facilities",
    "service",
    "services"
}

# -----------------------------
# Medical Keywords
# -----------------------------
MEDICAL_KEYWORDS = {
    "diabetes",
    "hypertension",
    "blood pressure",
    "bp",
    "fever",
    "cold",
    "cough",
    "covid",
    "virus",
    "infection",
    "heart",
    "kidney",
    "liver",
    "brain",
    "cancer",
    "disease",
    "symptom",
    "symptoms",
    "treatment",
    "medicine",
    "tablet",
    "health",
    "vaccination",
    "first aid"
}


def _contains_word(text, word):
    """
    Whole-word / whole-phrase match instead of a raw substring check.
    Prevents short keywords like 'ct' or 'bp' from matching inside
    unrelated words (e.g. 'contact', 'actually', 'expect').
    """
    pattern = r"(?<!\w)" + re.escape(word) + r"(?!\w)"
    return re.search(pattern, text) is not None


def classify(question):

    question = question.lower().strip()

    # Exact greeting match
    if question in GREETINGS:
        return "greeting"

    # Greeting as the start of a longer message, e.g. "hi, what are your timings"
    for g in GREETINGS:
        if question.startswith(g + " ") or question.startswith(g + ",") or question.startswith(g + "!"):
            return "greeting"

    for word in HOSPITAL_KEYWORDS:
        if _contains_word(question, word):
            return "hospital"

    for word in MEDICAL_KEYWORDS:
        if _contains_word(question, word):
            return "medical"

    return "unknown"


if __name__ == "__main__":

    while True:

        q = input("Question : ")

        if q.lower() == "exit":
            break

        print(classify(q))
