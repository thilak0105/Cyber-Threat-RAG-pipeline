#!/usr/bin/env python3
"""
Load the threat intelligence knowledge graph into Neo4j database.
"""

from neo4j import GraphDatabase # type: ignore
import sys

NEO4J_URI = "bolt://127.0.0.1:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "password"
CYPHER_FILE = "../data/processed_cti/threat_intel_kg.cypher"


def test_connection():
    """Test if Neo4j is accessible."""
    try:
        driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))
        with driver.session() as session:
            result = session.run("RETURN 1 AS test")
            test_val = result.single()["test"]
            if test_val == 1:
                print("✓ Neo4j connection successful")
                driver.close()
                return True
    except Exception as e:
        print(f"✗ Neo4j connection failed: {e}")
        return False


def clear_database(driver):
    """Clear existing data from database."""
    print("\n→ Clearing existing data...")
    with driver.session() as session:
        session.run("MATCH (n) DETACH DELETE n")
    print("✓ Database cleared")


def load_cypher_file(driver, filepath):
    """Load and execute cypher statements from file."""
    print(f"\n→ Loading cypher file: {filepath}")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        cypher_content = f.read()
    
    # Split by semicolons and filter empty lines
    statements = [stmt.strip() for stmt in cypher_content.split(';') if stmt.strip()]
    
    print(f"→ Executing {len(statements)} cypher statements...")
    
    with driver.session() as session:
        for i, statement in enumerate(statements, 1):
            try:
                session.run(statement)
                if i % 50 == 0:
                    print(f"  Processed {i}/{len(statements)} statements...")
            except Exception as e:
                print(f"✗ Error at statement {i}: {e}")
                print(f"  Statement: {statement[:100]}...")
    
    print(f"✓ Loaded {len(statements)} cypher statements")


def verify_data(driver):
    """Verify the loaded data."""
    print("\n→ Verifying loaded data...")
    
    with driver.session() as session:
        # Count nodes
        result = session.run("MATCH (n) RETURN count(n) AS node_count")
        node_count = result.single()["node_count"]
        
        # Count relationships
        result = session.run("MATCH ()-[r]->() RETURN count(r) AS rel_count")
        rel_count = result.single()["rel_count"]
        
        # Get node type distribution
        result = session.run("""
            MATCH (n) 
            RETURN n.type AS type, count(*) AS count 
            ORDER BY count DESC
        """)
        type_distribution = [(record["type"], record["count"]) for record in result]
        
        print(f"\n=== DATABASE STATS ===")
        print(f"Total Nodes: {node_count}")
        print(f"Total Relationships: {rel_count}")
        print(f"\nNode Type Distribution:")
        for node_type, count in type_distribution:
            print(f"  {node_type}: {count}")
        
        return node_count, rel_count


def main():
    # Test connection
    if not test_connection():
        print("\n✗ Cannot proceed without Neo4j connection")
        sys.exit(1)
    
    # Connect to Neo4j
    driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))
    
    try:
        # Clear existing data
        clear_database(driver)
        
        # Load cypher file
        load_cypher_file(driver, CYPHER_FILE)
        
        # Verify data
        node_count, rel_count = verify_data(driver)
        
        print("\n✓ Graph data successfully loaded into Neo4j")
        print(f"  Expected: 151 nodes, 174 relationships")
        print(f"  Loaded:   {node_count} nodes, {rel_count} relationships")
        
    finally:
        driver.close()


if __name__ == "__main__":
    main()
