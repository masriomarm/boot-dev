def new_collection(initial_docs):
    doc = initial_docs.copy()

    def add_collection(content):
        doc.append(content)
        return doc
    return add_collection


new_collection = new_collection(["doc1", "doc2", "doc3"])
print(new_collection("doc4"))
# ['doc1', 'doc2', 'doc3', 'doc4']
print(new_collection("doc5"))
# ['doc1', 'doc2', 'doc3', 'doc4', 'doc5']
