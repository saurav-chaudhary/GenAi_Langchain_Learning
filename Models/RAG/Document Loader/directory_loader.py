from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    path="books",  # this is the directory where all the pdf files are stored
    glob="*.pdf",  # this is the pattern to match all the pdf files in the directory
    loader_cls=PyPDFLoader,  # this is the loader class to use for loading the pdf files
)

# docs = loader.load()

# for doc in docs:
#     print(doc.metadata)

docs = loader.lazy_load()

for doc in docs:
    print(doc.metadata)
