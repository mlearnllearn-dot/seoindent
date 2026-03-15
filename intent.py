def analyze_intent(keyword: str) -> str:
    keyword = keyword.lower()

    transactional = ["buy", "price", "order", "download", "deal"]
    commercial = ["best", "top", "compare", "review"]
    navigational = ["login", "official", "website", "dashboard"]

    if any(word in keyword for word in transactional):
        return "Transactional"
    elif any(word in keyword for word in commercial):
        return "Commercial"
    elif any(word in keyword for word in navigational):
        return "Navigational"
    else:
        return "Informational"
