import tiktoken

enc=tiktoken.encoding_for_model("gpt-4o")

text ="Hey There! My name is Hitesh Suryavanshi"
tokens =enc.encode(text)

print("Tokens: ",tokens)


decode= enc.decode([25216, 3274, 0, 3673, 1308, 382, 487, 3915, 71, 336, 4248, 407, 616, 3686])
print("Decoded: ",decode)

