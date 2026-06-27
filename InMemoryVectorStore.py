from langchain_core.vectorstores import InMemoryVectorStore
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.document_loaders import CSVLoader

vector_store = InMemoryVectorStore(     #指定向量存储使用的的文本转向量的模型
    embedding=DashScopeEmbeddings()
)

loader = CSVLoader(
    file_path="D:\临时存放处\ki.csv",
    encoding="utf-8",
    source_column="source"      #指定数据源列
)

documents1 = loader.load()


vector_store.add_documents(
    documents=documents1,        #被添加的文档，类型list[Document]
    ids=["id"+str(i) for i in range(1,len(documents1)+1)]        #给添加的文档提供id(字符串)list[str]
)

vector_store.delete(ids=["id2"])

result = vector_store.similarity_search(
    "向量数据库跟langchain有高效的配合",
    k=2     #返回的相似数据的数量
)
print(result)