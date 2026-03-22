def retrieve_chunks(vectorstore,query,k):
    results = vectorstore.similarity_search( query,
                                            k=k
    )
    return results