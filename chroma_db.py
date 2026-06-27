from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.document_loaders import CSVLoader
import os


vector_store =Chroma(     
    collection_name="test1",     #为当前向量存储起个名字，类似数据库的表名
    embedding_function=DashScopeEmbeddings(),
    persist_directory="./chroma_外部向量持久化存储"     #指定向量存储的目录
)

loader = CSVLoader(
    file_path="D:\临时存放处\ki.csv",
    encoding="utf-8",
    source_column="source"      #指定数据源列
)
documents1 = loader.load()      

#新增
vector_store.add_documents(
    documents=documents1,        #被添加的文档，类型list[Document]
    ids=["id"+str(i) for i in range(1,len(documents1)+1)]        #给添加的文档提供id(字符串)list[str]
)                                                                #第一行 source,text 是【表头】，不是数据！所以id1 对应的是第二行的真实内容
#删除
vector_store.delete(ids=["id3"])
#检索并返回相似数据
result = vector_store.similarity_search(
    "向量数据库跟langchain有高效的配合",
    k=2,     #返回的相似数据的数量
    filter={"source": "LangChain官方文档"}     #过滤条件，指定source列的值为XX
)
print(result)
print("向量库文件夹在这里：", os.path.abspath("./chroma_外部向量持久化存储"))