class Retriever:
    def __init__(self, documents):
        self.documents = documents  # Document 객체 리스트를 받아서 보관

    def search(self, keyword):
        found = []
        for d in self.documents:
            if keyword in d.text:
                found.append(d)
        return found


r = Retriever(docs)
for d in r.search("규정") + r.search("연차"):
    print(d.title)
