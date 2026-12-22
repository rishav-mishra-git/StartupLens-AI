from langchain_text_splitters import RecursiveCharacterTextSplitter

document = """
Sports merchandise businesses sell jerseys, shoes,
accessories and collectible items.

Cricket memorabilia includes signed jerseys, bats
and other products associated with famous players.

Businesses selling official merchandise may require
licensing agreements with players and sports boards.

E-commerce platforms allow businesses to reach
customers across different geographical locations.

Social media marketing helps businesses promote
their products and engage with potential customers.
"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size=150,
    chunk_overlap=30
)

chunks = splitter.split_text(document)

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {i}:")
    print(chunk)
    print("Length:", len(chunk))