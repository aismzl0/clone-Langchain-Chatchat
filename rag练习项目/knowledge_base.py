import os
import config_data as config
import hashlib
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter


def check_md5(md5_str:str):
    """检查知识库文件的MD5值是否发生变化"""
    if not os.path.exists(config.md5_path):
        # 如果MD5文件不存在，说明知识库文件可能是新的，返回False
        open(config.md5_path,"w",encoding="utf-8").close()      #创建一个空的MD5文件
        return False
    else:
        for line in open(config.md5_path,"r",encoding="utf-8").readlines():
            line = line.strip()
            if line == md5_str:
                # 如果MD5值匹配，说明知识库文件没有发生变化，返回True
                return True
        return False


def save_md5(md5_str:str):
    """保存知识库文件的MD5值"""
    with open(config.md5_path,"a",encoding="utf-8") as f:
        f.write(md5_str + "\n")


def get_string_md5(input_str:str,encoding="utf-8"):
    """获取字符串的MD5值"""
    
    #将字符串转换为bytes字节数组
    str_bytes = input_str.encode(encoding=encoding)

    #创建MD5对象
    md5_obj = hashlib.md5()  
    md5_obj.update(str_bytes)       #更新MD5对象
    md5_hex = md5_obj.hexdigest()       #获取MD5值的十六进制表示

    return md5_hex


class KnowledgeBaseBaseService(object):
    def __init__(sself):
        #如果数据库文件夹不存在，则创建
        os.makedirs(config.persist_directory,exist_ok=True)
        self.chroma = Chroma(
            collectuon_name=config.collectuon_name,     #数据库的表名
            embedding_function=DashScopeEmbeddings(model="text-embedding-v4"),
            persist_directory=config.persist_directory,     #数据库本地存储文件夹
        )      #向量存储的实例chroma向量库对象
        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size,       #分割后的块大小
            chunk_overlap=config.chunk_overlap,     #分割后的块重叠部分大小
            separators=config.separators,       #分割符列表，按照优先级顺序进行分割
            length_function=len,        #计算文本长度的函数
        )     #文本分割器实例，负责将文本分割成适合存储和检索的块

    
        def upload_by_str(self,data,filename):
            """将传入的字符串进行向量化,存入向量库中"""
            md5_hex = get_string_md5(data)

            if check_md5(md5_hex):
                print(f"{filename}文件没有发生变化，无需更新知识库")
                return
            
