
import re


class InvalidRequirementError(ValueError):
    pass


def validate_software_requirement(requirement: str) -> str:
    text = requirement.strip()

    # Reject numbers-only, symbols-only, and very short inputs
    if not re.search(r"[a-zA-Z]", text):
        raise InvalidRequirementError(
            "Please enter a meaningful software requirement."
        )

    if len(text.split()) < 5:
        raise InvalidRequirementError(
            "Please describe the software functionality "
            "in at least 5 words."
        )

    # Reject repeated meaningless characters
    if len(set(re.sub(r"\s+", "", text.lower()))) <= 2:
        raise InvalidRequirementError(
            "Please enter a meaningful software requirement."
        )

    # Reject common conversational or creative requests
    non_software_patterns = [
        r"\bsing\b.*\bsong\b",
        r"\bwrite\b.*\bpoem\b",
        r"\btell\b.*\bjoke\b",
        r"\btell\b.*\bstory\b",
        r"\bwhat\s+is\s+the\s+weather\b",
        r"\bhow\s+are\s+you\b",
    ]

    for pattern in non_software_patterns:
        if re.search(pattern, text, re.IGNORECASE):
            raise InvalidRequirementError(
                "This input is not a software requirement. "
                "Please describe a software feature, "
                "business rule, or expected system behavior."
            )

    return text
