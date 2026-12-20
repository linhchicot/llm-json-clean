from llm_json_clean import clean
assert clean('<think>reasoning {x}</think>{"a":1}')=={"a":1}
assert clean('```json\n[1,2]\n```')==[1,2]
assert clean('Here: {"b":"c"} done')=={"b":"c"}
print("tests pass")
