# \n\n -> represent paragraph
# \n line base
# '-' word
# '' char
#
# so how recursive text splitter works so it depend on chunk size of chunk size large it will split based on paragraph if more we small chunk it split based on paragraph to character.

from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """
    Artificial Intelligence (AI) is transforming the way people interact with technology. Over the past decade, advancements in machine learning, natural language processing, and computer vision have enabled systems to perform tasks that were once considered exclusive to human intelligence.

Machine learning is a subset of AI that focuses on building algorithms capable of learning patterns from data. Instead of being explicitly programmed for every scenario, these algorithms improve their performance as they are exposed to more examples. Popular machine learning techniques include supervised learning, unsupervised learning, and reinforcement learning.

Natural Language Processing (NLP) is another important branch of AI. NLP enables computers to understand, interpret, and generate human language. Applications of NLP include chatbots, language translation systems, sentiment analysis tools, and search engines. Recent developments in large language models have significantly improved the quality of machine-generated text.

Computer vision allows machines to analyze and understand visual information from images and videos. Common applications include facial recognition, autonomous vehicles, medical image analysis, and quality inspection in manufacturing. Deep learning models such as convolutional neural networks have played a major role in advancing computer vision capabilities.

Despite its benefits, AI also presents several challenges. Ethical concerns such as bias, privacy, transparency, and accountability must be addressed to ensure responsible deployment. Organizations and governments are actively working on frameworks and regulations to guide the development and use of AI technologies.

The future of AI is expected to bring even greater innovations. Researchers are exploring areas such as artificial general intelligence, multimodal systems, and human-AI collaboration. As AI continues to evolve, it has the potential to reshape industries, create new opportunities, and improve the quality of life for people around the world.

In software development, AI-powered tools are increasingly being used to assist programmers. These tools can generate code, identify bugs, suggest optimizations, and automate repetitive tasks. Developers can leverage AI assistants to increase productivity and focus on solving complex business problems.

Cloud computing has also contributed significantly to the growth of AI. By providing scalable infrastructure and powerful computing resources, cloud platforms make it easier for organizations to train and deploy machine learning models. Services such as managed databases, object storage, and serverless computing further simplify the development process.

Data plays a crucial role in AI systems. The quality, quantity, and diversity of data directly impact model performance. Organizations invest significant effort in data collection, cleaning, labeling, and validation to ensure reliable outcomes. Poor-quality data can lead to inaccurate predictions and biased decision-making.

As technology continues to advance, the relationship between humans and AI will become increasingly important. Success will depend not only on technical innovation but also on thoughtful consideration of social, ethical, and economic factors. Balancing these considerations will help ensure that AI technologies are developed and deployed in ways that benefit society as a whole.
"""

splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=0)
chunk = splitter.split_text(text)
print(chunk)
