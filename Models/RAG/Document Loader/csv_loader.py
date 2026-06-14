from langchain_community.document_loaders import csv_loader

loader = csv_loader("example.csv")  # every page means every row in csv file
docs = loader.load()
