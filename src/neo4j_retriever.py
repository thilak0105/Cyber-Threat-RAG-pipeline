from neo4j import GraphDatabase  # type: ignore

NEO4J_URI = "bolt://127.0.0.1:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "neo4j1234"


class Neo4jRetriever:
    def __init__(self):
        self.driver = GraphDatabase.driver(
            NEO4J_URI,
            auth=(NEO4J_USER, NEO4J_PASSWORD)
        )

    def close(self):
        self.driver.close()

    def get_facts_from_question(self, question):
        """
        Improved dynamic retrieval:
        - Matches any node whose label appears in the question
        - Case-insensitive matching
        - No hardcoded keyword list
        """

        query = """
        MATCH (n)-[r]->(x)
        WHERE toLower($question) CONTAINS toLower(n.label)
        RETURN n.label AS entity,
               n.type AS entity_type,
               type(r) AS relation,
               x.label AS related_entity,
               x.type AS related_entity_type
        """

        with self.driver.session() as session:
            result = session.run(query, question=question)
            return [record.data() for record in result]


if __name__ == "__main__":
    retriever = Neo4jRetriever()

    test_question = "What tools are used in Phishing?"
    results = retriever.get_facts_from_question(test_question)

    for r in results:
        print(r)

    retriever.close()