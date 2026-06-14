# split based on character length it does not care about the semantic meaning of the text, it just splits based on the number of characters. This is useful for splitting large documents into smaller chunks that can be processed by the RAG model.
# but it is very simple and may not always produce the best results, especially if the text contains long sentences or paragraphs that are split in the middle. It is also not ideal for languages that do not use spaces to separate words, such as Chinese or Japanese.

from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("Saurabh_Chaudhary.pdf")
text = loader.load()


# text = """
# This is an example of a long document that we want to split into smaller chunks. The RAG model can only process a certain number of characters at a time, so we need to split this document into smaller pieces. We can use the CharacterTextSplitter from the langchain library to do this. The CharacterTextSplitter will split the text based on the number of characters we specify. For example, if we want to split the text into chunks of 100 characters, we can use the following code:
# """
spliter = CharacterTextSplitter(
    chunk_size=100,  # the number of characters in each chunk
    chunk_overlap=0,  # the number of characters to overlap between chunks
    separator=" ",
)
# chunk overlap helps if somehow some chracter left during chunk chunk over lap help to regain it. so 10 to 20 % is a good number.
res = spliter.split_documents(text)

print(res[0].page_content)  # print the first chunk of text
