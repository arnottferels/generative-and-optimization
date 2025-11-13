def make_marks(min_, max_, max_marks=5):
    if max_marks < 2:
        max_marks = 2
    num_inner = max_marks - 2
    step = (max_ - min_) / (num_inner + 1) if num_inner > 0 else 1
    marks = {min_: str(min_)}
    for i in range(1, num_inner + 1):
        marks[round(min_ + step * i)] = str(round(min_ + step * i))
    marks[max_] = str(max_)
    return marks
