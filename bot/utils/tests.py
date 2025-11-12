max_counts = {
    "sihr": 23,
    "evil-eye": 15,
    "gin": 22,
    "ashik": 15,
}

def test_result(question_n: int, test_name: str, yes_answers: int):
    test_max_count = max_counts.get(test_name)

    if test_max_count == question_n:
        half = test_max_count / 2
        return yes_answers >= half
    
    return None