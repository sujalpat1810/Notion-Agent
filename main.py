"""
Notion Agent - Interactive CLI for Notion CRUD Operations
"""

import os
import sys
from dotenv import load_dotenv
from notion_agent import NotionAgent
import json


def print_menu():
    """Display the main menu"""
    print("\n" + "="*60)
    print("🚀 NOTION AGENT - CRUD Operations")
    print("="*60)
    print("\n📚 DATABASE OPERATIONS:")
    print("  1. List all databases")
    print("  2. Get database info")
    print("  3. Query database")
    
    print("\n📄 PAGE OPERATIONS (CRUD):")
    print("  4. Create a new page")
    print("  5. Read a page")
    print("  6. Update a page")
    print("  7. Delete a page (archive)")
    
    print("\n🔍 SEARCH & UTILITY:")
    print("  8. Search pages/databases")
    print("  9. Get page content (blocks)")
    print("  10. Add content to page")
    
    print("\n  0. Exit")
    print("="*60)


def list_databases(agent: NotionAgent):
    """List all accessible databases"""
    print("\n📚 Fetching databases...")
    databases = agent.list_databases()
    
    if not databases:
        print("No databases found or accessible.")
        return
    
    print(f"\nFound {len(databases)} database(s):\n")
    for idx, db in enumerate(databases, 1):
        title = "Untitled"
        if db.get("title") and len(db["title"]) > 0:
            title = db["title"][0].get("plain_text", "Untitled")
        
        print(f"{idx}. {title}")
        print(f"   ID: {db['id']}")
        print(f"   URL: {db.get('url', 'N/A')}\n")


def get_database_info(agent: NotionAgent):
    """Get detailed info about a database"""
    database_id = input("\nEnter database ID: ").strip()
    
    if not database_id:
        print("❌ Database ID is required!")
        return
    
    print("\n📊 Fetching database info...")
    database = agent.get_database(database_id)
    
    if database:
        print(f"\n{'='*60}")
        print(f"Database ID: {database.get('id', 'N/A')}")
        print(f"Created: {database.get('created_time', 'N/A')}")
        print(f"Last Edited: {database.get('last_edited_time', 'N/A')}")
        
        # Print properties schema
        properties = database.get('properties', {})
        if properties:
            print("\nProperties Schema:")
            for key, value in properties.items():
                print(f"  - {key}: {value.get('type', 'unknown')}")
        print(f"{'='*60}")


def query_database(agent: NotionAgent):
    """Query a database"""
    database_id = input("\nEnter database ID: ").strip()
    
    if not database_id:
        print("❌ Database ID is required!")
        return
    
    print("\n🔍 Querying database...")
    pages = agent.query_database(database_id)
    
    if not pages:
        print("No pages found in this database.")
        return
    
    print(f"\nFound {len(pages)} page(s):\n")
    for idx, page in enumerate(pages, 1):
        print(f"{idx}. Page ID: {page['id']}")
        
        # Try to get title
        properties = page.get('properties', {})
        for key, value in properties.items():
            if value.get('type') == 'title' and value.get('title'):
                if len(value['title']) > 0:
                    title = value['title'][0].get('plain_text', 'Untitled')
                    print(f"   Title: {title}")
                    break
        print(f"   URL: {page.get('url', 'N/A')}\n")


def create_page(agent: NotionAgent):
    """Create a new page in a database"""
    database_id = input("\nEnter database ID: ").strip()
    
    if not database_id:
        print("❌ Database ID is required!")
        return
    
    # Get database properties to know what fields are available
    print("\n📊 Fetching database schema...")
    database = agent.get_database(database_id)
    
    if not database:
        print("❌ Could not retrieve database info!")
        return
    
    properties = database.get('properties', {})
    print("\nAvailable properties:")
    for key, value in properties.items():
        print(f"  - {key} ({value.get('type', 'unknown')})")
    
    # Create basic page with title
    title_text = input("\n✍️  Enter page title: ").strip()
    
    if not title_text:
        print("❌ Title is required!")
        return
    
    # Find the title property name
    title_prop_name = None
    for key, value in properties.items():
        if value.get('type') == 'title':
            title_prop_name = key
            break
    
    if not title_prop_name:
        print("❌ No title property found in database!")
        return
    
    # Create page properties
    page_properties = {
        title_prop_name: agent.create_title_property(title_text)
    }
    
    # Optional: Add content
    add_content = input("\n📝 Add content to page? (y/n): ").strip().lower()
    children = None
    
    if add_content == 'y':
        content_text = input("Enter content: ").strip()
        if content_text:
            children = [agent.create_text_block(content_text)]
    
    # Create the page
    print("\n🚀 Creating page...")
    agent.create_page(database_id, page_properties, children)


def read_page(agent: NotionAgent):
    """Read a page by ID"""
    page_id = input("\nEnter page ID: ").strip()
    
    if not page_id:
        print("❌ Page ID is required!")
        return
    
    print("\n📖 Reading page...")
    page = agent.read_page(page_id)
    
    if page:
        agent.print_page_info(page)


def update_page(agent: NotionAgent):
    """Update a page's properties"""
    page_id = input("\nEnter page ID to update: ").strip()
    
    if not page_id:
        print("❌ Page ID is required!")
        return
    
    # Get current page info
    print("\n📖 Fetching current page info...")
    page = agent.read_page(page_id)
    
    if not page:
        print("❌ Could not retrieve page!")
        return
    
    # Show current properties
    print("\nCurrent properties:")
    properties = page.get('properties', {})
    for key, value in properties.items():
        print(f"  - {key} ({value.get('type', 'unknown')})")
    
    # Simple title update
    update_title = input("\n✍️  Enter new title (or press Enter to skip): ").strip()
    
    if not update_title:
        print("No changes made.")
        return
    
    # Find title property
    title_prop_name = None
    for key, value in properties.items():
        if value.get('type') == 'title':
            title_prop_name = key
            break
    
    if not title_prop_name:
        print("❌ No title property found!")
        return
    
    # Update the page
    new_properties = {
        title_prop_name: agent.create_title_property(update_title)
    }
    
    print("\n🔄 Updating page...")
    agent.update_page(page_id, new_properties)


def delete_page(agent: NotionAgent):
    """Delete (archive) a page"""
    page_id = input("\nEnter page ID to delete: ").strip()
    
    if not page_id:
        print("❌ Page ID is required!")
        return
    
    confirm = input(f"\n⚠️  Are you sure you want to delete page {page_id}? (y/n): ").strip().lower()
    
    if confirm != 'y':
        print("Delete cancelled.")
        return
    
    print("\n🗑️  Deleting page...")
    agent.delete_page(page_id)


def search_notion(agent: NotionAgent):
    """Search for pages and databases"""
    query = input("\n🔍 Enter search query: ").strip()
    
    print(f"\n🔍 Searching for '{query}'...")
    results = agent.search(query)
    
    if not results:
        print("No results found.")
        return
    
    print(f"\nFound {len(results)} result(s):\n")
    for idx, item in enumerate(results, 1):
        object_type = item.get('object', 'unknown')
        print(f"{idx}. {object_type.upper()}")
        print(f"   ID: {item['id']}")
        print(f"   URL: {item.get('url', 'N/A')}\n")


def get_page_content(agent: NotionAgent):
    """Get blocks (content) from a page"""
    page_id = input("\nEnter page ID: ").strip()
    
    if not page_id:
        print("❌ Page ID is required!")
        return
    
    print("\n📄 Fetching page content...")
    blocks = agent.get_block_children(page_id)
    
    if not blocks:
        print("No content blocks found.")
        return
    
    print(f"\nFound {len(blocks)} block(s):\n")
    for idx, block in enumerate(blocks, 1):
        block_type = block.get('type', 'unknown')
        print(f"{idx}. {block_type.upper()} (ID: {block['id']})")
        
        # Try to extract text content
        if block_type in ['paragraph', 'heading_1', 'heading_2', 'heading_3']:
            rich_text = block.get(block_type, {}).get('rich_text', [])
            if rich_text and len(rich_text) > 0:
                text = rich_text[0].get('plain_text', '')
                print(f"   Content: {text[:100]}...")
        print()


def add_content_to_page(agent: NotionAgent):
    """Add content blocks to a page"""
    page_id = input("\nEnter page ID: ").strip()
    
    if not page_id:
        print("❌ Page ID is required!")
        return
    
    content_text = input("\n✍️  Enter content to add: ").strip()
    
    if not content_text:
        print("❌ Content is required!")
        return
    
    # Create a paragraph block
    children = [agent.create_text_block(content_text)]
    
    print("\n➕ Adding content...")
    agent.append_block_children(page_id, children)


def main():
    """Main function"""
    # Load environment variables
    load_dotenv()
    
    api_key = os.getenv("NOTION_API_KEY")
    
    if not api_key:
        print("❌ Error: NOTION_API_KEY not found in .env file!")
        print("Please add your Notion API key to the .env file.")
        sys.exit(1)
    
    # Initialize Notion agent
    print("🔧 Initializing Notion Agent...")
    agent = NotionAgent(api_key)
    print("✅ Connected to Notion API!")
    
    # Main loop
    while True:
        print_menu()
        choice = input("\n👉 Select an option (0-10): ").strip()
        
        if choice == "0":
            print("\n👋 Goodbye!")
            break
        elif choice == "1":
            list_databases(agent)
        elif choice == "2":
            get_database_info(agent)
        elif choice == "3":
            query_database(agent)
        elif choice == "4":
            create_page(agent)
        elif choice == "5":
            read_page(agent)
        elif choice == "6":
            update_page(agent)
        elif choice == "7":
            delete_page(agent)
        elif choice == "8":
            search_notion(agent)
        elif choice == "9":
            get_page_content(agent)
        elif choice == "10":
            add_content_to_page(agent)
        else:
            print("\n❌ Invalid option! Please try again.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
