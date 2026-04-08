# Author: HIMANSHU TRIPATHI
# Task 2: Pico-8 RAG Database Implementation

import pandas as pd

def pico8_retrieval_logic(user_query):
    print(f"Searching for: {user_query}")
    try:
        # Load the dataset created in Task 1 [cite: 19]
        dataset = pd.read_csv('games_dataset.csv')
        
        # Keyword-based retrieval for Pico-8 code snippets
        search_terms = user_query.lower().split()
        
        for index, row in dataset.iterrows():
            if any(term in str(row['description']).lower() for term in search_terms):
                return f"\n[RAG Result]\nGame: {row['name']}\nCode Found:\n{row['game_code']}"
        
        return "No specific code snippet found in local database."
    
    except Exception as e:
        return f"Database error: {e}"

if __name__ == "__main__":
    print("Pico-8 RAG System Starting...")
    # Example query for code generation [cite: 19]
    test_query = "character movement"
    print(pico8_retrieval_logic(test_query))