# 🚀 Notion Agent - CRUD Operations

A Python-based agent for performing CRUD (Create, Read, Update, Delete) operations with the Notion API.

## 📋 Features

- **Database Operations**
  - List all accessible databases
  - Get database information and schema
  - Query databases with filters and sorting

- **Page Operations (CRUD)**
  - ✅ **Create**: Add new pages to databases
  - 📖 **Read**: Retrieve page information
  - 🔄 **Update**: Modify page properties
  - 🗑️ **Delete**: Archive pages (soft delete)

- **Content Management**
  - Get page content (blocks)
  - Add content to pages
  - Update and delete blocks

- **Search & Utility**
  - Search across pages and databases
  - Helper methods for creating text and headings
  - Interactive CLI interface

## 🛠️ Setup

### Prerequisites

- Python 3.7 or higher
- A Notion account with API access
- A Notion integration token

### Installation

1. **Clone or download this project**

2. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Configure your API key**
   
   Create a `.env` file in the project root and add your Notion API key:
   ```
   NOTION_API_KEY=your_notion_api_key_here
   ```

### 🔑 Getting Notion API Access

1. Go to https://www.notion.so/my-integrations
2. Click "New integration"
3. Give it a name and select the workspace
4. Copy the "Internal Integration Token"
5. Share your databases/pages with the integration:
   - Open the database in Notion
   - Click "..." (more menu)
   - Click "Add connections"
   - Select your integration

## 🚀 Usage

### Running the Agent

```powershell
python main.py
```

This will launch an interactive CLI menu with the following options:

### Menu Options

#### 📚 Database Operations
1. **List all databases** - View all databases your integration can access
2. **Get database info** - View detailed schema and properties of a specific database
3. **Query database** - Retrieve all pages from a database

#### 📄 Page Operations (CRUD)
4. **Create a new page** - Add a new page to a database with title and content
5. **Read a page** - View page properties and metadata
6. **Update a page** - Modify page properties (e.g., change title)
7. **Delete a page** - Archive a page (soft delete)

#### 🔍 Search & Utility
8. **Search pages/databases** - Search across your Notion workspace
9. **Get page content** - View all content blocks in a page
10. **Add content to page** - Append new content blocks to a page

## 💻 Programmatic Usage

You can also use the `NotionAgent` class directly in your Python scripts:

```python
from dotenv import load_dotenv
import os
from notion_client import NotionAgent

# Load API key
load_dotenv()
api_key = os.getenv("NOTION_API_KEY")

# Initialize agent
agent = NotionAgent(api_key)

# List databases
databases = agent.list_databases()
print(f"Found {len(databases)} databases")

# Create a page
database_id = "your-database-id"
properties = {
    "Name": agent.create_title_property("My New Page")
}
content = [agent.create_text_block("Hello from Notion Agent!")]
page = agent.create_page(database_id, properties, content)

# Read a page
page = agent.read_page("page-id")
agent.print_page_info(page)

# Update a page
new_properties = {
    "Name": agent.create_title_property("Updated Title")
}
agent.update_page("page-id", new_properties)

# Delete a page
agent.delete_page("page-id")

# Query a database
pages = agent.query_database(database_id)
print(f"Found {len(pages)} pages")

# Search
results = agent.search("search term")
```

## 📝 Examples

### Creating a Page with Content

```python
# Create page with heading and paragraph
database_id = "abc123..."
properties = {
    "Name": agent.create_title_property("Project Notes")
}
children = [
    agent.create_heading_block("Introduction", level=1),
    agent.create_text_block("These are my project notes."),
    agent.create_heading_block("Tasks", level=2),
    agent.create_text_block("1. Task one\n2. Task two")
]

page = agent.create_page(database_id, properties, children)
```

### Querying with Filters

```python
# Query pages with a specific filter
filter_obj = {
    "property": "Status",
    "select": {
        "equals": "In Progress"
    }
}

pages = agent.query_database(database_id, filter_obj=filter_obj)
```

### Adding Content to Existing Page

```python
# Append new blocks to a page
page_id = "xyz789..."
new_content = [
    agent.create_text_block("Additional notes added on " + str(datetime.now())),
    agent.create_heading_block("Updates", level=2)
]

agent.append_block_children(page_id, new_content)
```

## 📁 Project Structure

```
notion-agent/
├── main.py              # Interactive CLI application
├── notion_client.py     # NotionAgent class with CRUD operations
├── requirements.txt     # Python dependencies
├── .env                 # API key configuration
├── .env.example         # Example environment file
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## 🔒 Security Notes

- ⚠️ Never commit your `.env` file to version control
- The `.gitignore` file is configured to exclude `.env`
- Keep your Notion API key secure and don't share it publicly

## 📚 API Reference

### NotionAgent Methods

#### Database Operations
- `list_databases()` - List all accessible databases
- `get_database(database_id)` - Get database information
- `query_database(database_id, filter_obj, sorts)` - Query database with filters

#### Page Operations (CRUD)
- `create_page(database_id, properties, children)` - Create new page
- `read_page(page_id)` - Get page by ID
- `update_page(page_id, properties)` - Update page properties
- `delete_page(page_id)` - Archive page

#### Block Operations
- `get_block_children(block_id)` - Get child blocks
- `append_block_children(block_id, children)` - Add blocks
- `update_block(block_id, block_data)` - Update block
- `delete_block(block_id)` - Delete block

#### Helper Methods
- `create_text_block(text)` - Create paragraph block
- `create_heading_block(text, level)` - Create heading block
- `create_title_property(title)` - Create title property
- `print_page_info(page)` - Display formatted page info

## 🐛 Troubleshooting

### Common Issues

1. **"NOTION_API_KEY not found"**
   - Make sure the `.env` file exists in the project directory
   - Verify the API key is correctly set in `.env`

2. **"No databases found"**
   - Make sure you've shared your databases with the integration
   - In Notion: Database → ... → Add connections → Select your integration

3. **"Error creating page"**
   - Check that the database ID is correct
   - Verify the properties match the database schema
   - Ensure the integration has write permissions

## 📖 Resources

- [Notion API Documentation](https://developers.notion.com/)
- [notion-client-py GitHub](https://github.com/ramnes/notion-sdk-py)
- [Notion API Reference](https://developers.notion.com/reference)

## 📄 License

This project is open source and available for personal and educational use.

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

---

**Built with ❤️ using the Notion API**
