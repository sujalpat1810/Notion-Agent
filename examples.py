"""
Example usage scripts for the Notion Agent
Run these examples after setting up your API key
"""

from dotenv import load_dotenv
import os
from notion_agent import NotionAgent

# Load environment variables
load_dotenv()
api_key = os.getenv("NOTION_API_KEY")

# Initialize agent
agent = NotionAgent(api_key)

print("="*60)
print("NOTION AGENT - Example Scripts")
print("="*60)

# Example 1: List all databases
print("\n1️⃣ Listing all databases...")
databases = agent.list_databases()
print(f"   Found {len(databases)} database(s)")

if databases:
    for db in databases[:3]:  # Show first 3
        title = "Untitled"
        if db.get("title") and len(db["title"]) > 0:
            title = db["title"][0].get("plain_text", "Untitled")
        print(f"   - {title} (ID: {db['id']})")

# Example 2: Search for pages
print("\n2️⃣ Searching for pages...")
results = agent.search(query="", filter_obj={"property": "object", "value": "page"})
print(f"   Found {len(results)} page(s)")

# Example 3: Create a simple page (if you have a database)
print("\n3️⃣ To create a page, use:")
print("""
    database_id = "your-database-id"
    properties = {
        "Name": agent.create_title_property("My New Page")
    }
    content = [agent.create_text_block("Hello from Notion Agent!")]
    page = agent.create_page(database_id, properties, content)
""")

# Example 4: Read a page (if you have a page ID)
print("\n4️⃣ To read a page, use:")
print("""
    page_id = "your-page-id"
    page = agent.read_page(page_id)
    agent.print_page_info(page)
""")

# Example 5: Update a page
print("\n5️⃣ To update a page, use:")
print("""
    page_id = "your-page-id"
    new_properties = {
        "Name": agent.create_title_property("Updated Title")
    }
    agent.update_page(page_id, new_properties)
""")

# Example 6: Delete a page
print("\n6️⃣ To delete a page, use:")
print("""
    page_id = "your-page-id"
    agent.delete_page(page_id)
""")

print("\n" + "="*60)
print("✅ Examples completed! Use main.py for interactive mode.")
print("="*60)
