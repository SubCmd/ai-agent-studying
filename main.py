words = ["Python", "AI", "RAG", "Python", "AI", "MCP", "Python", "RAG"]

frequent_words = {}

for word in words:
    frequent_words[word] = frequent_words.get(word, 0) + 1

print(frequent_words)
