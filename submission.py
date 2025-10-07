import re


def lesson_1(input_string: str):
    # https://regexone.com/lesson/introduction_abcs
    pattern = r"abc"
    return re.search(pattern, input_string)


def lesson_1_and_a_half(input_string: str):
    # https://regexone.com/lesson/letters_and_digits
    pattern = r"\d\d\d"
    return re.search(pattern, input_string)


def lesson_2(input_string: str):
    # https://regexone.com/lesson/wildcards_dot
    pattern = r"\."
    return re.search(pattern, input_string)


def lesson_3(input_string: str):
    # https://regexone.com/lesson/matching_characters
    pattern = r"[cmf]an"
    return re.search(pattern, input_string)


def lesson_4(input_string: str):
    # https://regexone.com/lesson/excluding_characters
    pattern = r"[hd]og"
    return re.search(pattern, input_string)


def lesson_5(input_string: str):
    # https://regexone.com/lesson/character_ranges
    pattern = r"[A-C][n-p][a-c]"
    return re.search(pattern, input_string)


def lesson_6(input_string: str):
    # https://regexone.com/lesson/repeating_characters
    pattern = r"waz{3,5}up"
    return re.search(pattern, input_string)


def lesson_7(input_string: str):
    # https://regexone.com/lesson/kleene_operators
    pattern = r"aa+b*c+"
    return re.search(pattern, input_string)


def lesson_8(input_string: str):
    # https://regexone.com/lesson/optional_characters
    pattern = r"\d+ files? found\?"
    return re.search(pattern, input_string)


def lesson_9(input_string: str):
    # https://regexone.com/lesson/whitespaces
    pattern = r"\d\.\s+abc"
    return re.search(pattern, input_string)


def lesson_10(input_string: str):
    # https://regexone.com/lesson/line_beginning_end
    pattern = r"^Mission: successful$"
    return re.search(pattern, input_string)


def lesson_11(input_string: str):
    # https://regexone.com/lesson/capturing_groups
    pattern = r"^(file.+)\.pdf$"

    if m := re.search(pattern, input_string):
        return m.group(1)


def lesson_12(input_string: str):
    # https://regexone.com/lesson/nested_groups
    pattern = r"(\w+ (\d+))"

    if m := re.search(pattern, input_string):
        return m.group(1), m.group(2)


def lesson_13(input_string: str):
    # https://regexone.com/lesson/more_groups
    pattern = r"(\d+)x(\d+)"

    if m := re.search(pattern, input_string):
        return m.group(1), m.group(2)


def lesson_14(input_string: str):
    # https://regexone.com/lesson/conditionals
    pattern = r"I love (cats|dogs)"
    return re.search(pattern, input_string)


def lesson_15(input_string: str):
    # https://regexone.com/lesson/misc_meta_characters
    pattern = r".*"
    return re.search(pattern, input_string)
