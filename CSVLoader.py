from langchain_community.document_loaders import CSVLoader


loader = CSVLoader(
    file_path="D:\临时存放处\ki.txt",
    encoding="utf-8"
)

documents = loader.load()
for document in documents: 
    print(document)