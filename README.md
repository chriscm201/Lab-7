# Lab-07: A little validation

## Overview

There's a final topic to explore purely in Python before we do web applications: **data validation** and **data standardization**.

## Regular Expression Playground

An *interactive* regular expression playground will be helpful here. We recommend [Regex101](https://regex101.com/) using *Python*-mode (if you don't use Python mode, things will not work the same when you try to transfer what you learn back into Python).

![Screenshot of the regex101 site, highlighting Python, the \d regular expression, four matches, and highlighted 0, 1, 2, and 3, while a, b, c, d, are ignored.](./docs/regex101highlights.jpg)

## Practice Problems

Work through the **regexone regular expression** tutorial. There are fifteen problems:

[**https://regexone.com/**](https://regexone.com/)

As you solve each of the fifteen problems, add your solution to each "lesson" function. Replacing:

```python
pattern = r""
```

... with your solution. For `lesson_1()`, you might write:

```python
def lesson_1(input_string):
    pattern = r"abc"
    return re.search(pattern, input_string)
```

Note: the "r" prefix refers to a "raw" Python string. A Python raw string interprets special characters like '\\' as actual strings, whereas the default strings we've used up to this point sometimes use those special characters to mark things like tabs ('\t') or newlines ('\n'). See also: [https://docs.python.org/3/reference/lexical_analysis.html#string-and-bytes-literals](https://docs.python.org/3/reference/lexical_analysis.html#string-and-bytes-literals)

Run the tests when you're ready:

```bash
python3 test_submission.py Lab_07_01
```

Tip you can run one lesson at a time but supplying a *pattern*, such as:

```bash
python3 test_submission.py Lab_07_01 -k lesson_02
```
