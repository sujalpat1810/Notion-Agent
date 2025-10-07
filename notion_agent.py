"""
Notion Client for CRUD Operations
Handles all interactions with the Notion API
"""

from notion_client import Client
from typing import Dict, List, Any, Optional
import json


class NotionAgent:
    """A wrapper class for Notion API with CRUD operations"""
    
    def __init__(self, api_key: str):
        """
        Initialize the Notion client
        
        Args:
            api_key: Notion API integration token
        """
        self.client = Client(auth=api_key)
    
    # ==================== DATABASE OPERATIONS ====================
    
    def list_databases(self) -> List[Dict[str, Any]]:
        """
        List all databases the integration has access to
        
        Returns:
            List of database objects
        """
        try:
            response = self.client.search(filter={"property": "object", "value": "database"})
            return response.get("results", [])
        except Exception as e:
            print(f"Error listing databases: {e}")
            return []
    
    def get_database(self, database_id: str) -> Dict[str, Any]:
        """
        Get a specific database by ID
        
        Args:
            database_id: The ID of the database
            
        Returns:
            Database object
        """
        try:
            return self.client.databases.retrieve(database_id=database_id)
        except Exception as e:
            print(f"Error retrieving database: {e}")
            return {}
    
    def query_database(self, database_id: str, filter_obj: Optional[Dict] = None, 
                      sorts: Optional[List] = None) -> List[Dict[str, Any]]:
        """
        Query a database with optional filters and sorting
        
        Args:
            database_id: The ID of the database
            filter_obj: Filter object for the query
            sorts: List of sort objects
            
        Returns:
            List of page objects matching the query
        """
        try:
            kwargs = {"database_id": database_id}
            if filter_obj:
                kwargs["filter"] = filter_obj
            if sorts:
                kwargs["sorts"] = sorts
            
            response = self.client.databases.query(**kwargs)
            return response.get("results", [])
        except Exception as e:
            print(f"Error querying database: {e}")
            return []
    
    # ==================== PAGE OPERATIONS (CRUD) ====================
    
    def create_page(self, database_id: str, properties: Dict[str, Any], 
                   children: Optional[List[Dict]] = None) -> Dict[str, Any]:
        """
        CREATE: Add a new page to a database
        
        Args:
            database_id: The ID of the parent database
            properties: Page properties (title, fields, etc.)
            children: Optional content blocks for the page
            
        Returns:
            Created page object
        """
        try:
            kwargs = {
                "parent": {"database_id": database_id},
                "properties": properties
            }
            if children:
                kwargs["children"] = children
            
            response = self.client.pages.create(**kwargs)
            print(f"✓ Page created successfully! ID: {response['id']}")
            return response
        except Exception as e:
            print(f"Error creating page: {e}")
            return {}
    
    def read_page(self, page_id: str) -> Dict[str, Any]:
        """
        READ: Get a page by its ID
        
        Args:
            page_id: The ID of the page
            
        Returns:
            Page object
        """
        try:
            return self.client.pages.retrieve(page_id=page_id)
        except Exception as e:
            print(f"Error reading page: {e}")
            return {}
    
    def update_page(self, page_id: str, properties: Dict[str, Any]) -> Dict[str, Any]:
        """
        UPDATE: Update a page's properties
        
        Args:
            page_id: The ID of the page to update
            properties: New properties to set
            
        Returns:
            Updated page object
        """
        try:
            response = self.client.pages.update(page_id=page_id, properties=properties)
            print(f"✓ Page updated successfully! ID: {page_id}")
            return response
        except Exception as e:
            print(f"Error updating page: {e}")
            return {}
    
    def delete_page(self, page_id: str) -> Dict[str, Any]:
        """
        DELETE: Archive (soft delete) a page
        
        Args:
            page_id: The ID of the page to archive
            
        Returns:
            Archived page object
        """
        try:
            response = self.client.pages.update(page_id=page_id, archived=True)
            print(f"✓ Page deleted (archived) successfully! ID: {page_id}")
            return response
        except Exception as e:
            print(f"Error deleting page: {e}")
            return {}
    
    # ==================== BLOCK OPERATIONS ====================
    
    def get_block_children(self, block_id: str) -> List[Dict[str, Any]]:
        """
        Get all child blocks of a block/page
        
        Args:
            block_id: The ID of the parent block
            
        Returns:
            List of block objects
        """
        try:
            response = self.client.blocks.children.list(block_id=block_id)
            return response.get("results", [])
        except Exception as e:
            print(f"Error getting block children: {e}")
            return []
    
    def append_block_children(self, block_id: str, children: List[Dict]) -> Dict[str, Any]:
        """
        Append content blocks to a page
        
        Args:
            block_id: The ID of the parent block/page
            children: List of block objects to append
            
        Returns:
            Response with appended blocks
        """
        try:
            response = self.client.blocks.children.append(block_id=block_id, children=children)
            print(f"✓ Blocks appended successfully!")
            return response
        except Exception as e:
            print(f"Error appending blocks: {e}")
            return {}
    
    def update_block(self, block_id: str, block_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Update a specific block
        
        Args:
            block_id: The ID of the block to update
            block_data: New block data
            
        Returns:
            Updated block object
        """
        try:
            response = self.client.blocks.update(block_id=block_id, **block_data)
            print(f"✓ Block updated successfully!")
            return response
        except Exception as e:
            print(f"Error updating block: {e}")
            return {}
    
    def delete_block(self, block_id: str) -> Dict[str, Any]:
        """
        Delete a block
        
        Args:
            block_id: The ID of the block to delete
            
        Returns:
            Deleted block object
        """
        try:
            response = self.client.blocks.delete(block_id=block_id)
            print(f"✓ Block deleted successfully!")
            return response
        except Exception as e:
            print(f"Error deleting block: {e}")
            return {}
    
    # ==================== SEARCH OPERATIONS ====================
    
    def search(self, query: str = "", filter_obj: Optional[Dict] = None) -> List[Dict[str, Any]]:
        """
        Search for pages and databases
        
        Args:
            query: Search query string
            filter_obj: Optional filter (e.g., {"property": "object", "value": "page"})
            
        Returns:
            List of matching pages/databases
        """
        try:
            kwargs = {}
            if query:
                kwargs["query"] = query
            if filter_obj:
                kwargs["filter"] = filter_obj
            
            response = self.client.search(**kwargs)
            return response.get("results", [])
        except Exception as e:
            print(f"Error searching: {e}")
            return []
    
    # ==================== HELPER METHODS ====================
    
    def create_text_block(self, text: str) -> Dict[str, Any]:
        """
        Helper: Create a paragraph text block
        
        Args:
            text: The text content
            
        Returns:
            Block object for paragraph
        """
        return {
            "object": "block",
            "type": "paragraph",
            "paragraph": {
                "rich_text": [{"type": "text", "text": {"content": text}}]
            }
        }
    
    def create_heading_block(self, text: str, level: int = 1) -> Dict[str, Any]:
        """
        Helper: Create a heading block
        
        Args:
            text: The heading text
            level: Heading level (1, 2, or 3)
            
        Returns:
            Block object for heading
        """
        heading_type = f"heading_{level}"
        return {
            "object": "block",
            "type": heading_type,
            heading_type: {
                "rich_text": [{"type": "text", "text": {"content": text}}]
            }
        }
    
    def create_title_property(self, title: str) -> Dict[str, Any]:
        """
        Helper: Create a title property for a page
        
        Args:
            title: The title text
            
        Returns:
            Property object for title
        """
        return {
            "title": [
                {
                    "type": "text",
                    "text": {"content": title}
                }
            ]
        }
    
    def print_page_info(self, page: Dict[str, Any]) -> None:
        """
        Helper: Print formatted page information
        
        Args:
            page: Page object to display
        """
        if not page:
            print("No page data to display")
            return
        
        print(f"\n{'='*60}")
        print(f"Page ID: {page.get('id', 'N/A')}")
        print(f"Created: {page.get('created_time', 'N/A')}")
        print(f"Last Edited: {page.get('last_edited_time', 'N/A')}")
        print(f"Archived: {page.get('archived', False)}")
        print(f"URL: {page.get('url', 'N/A')}")
        
        # Print properties
        properties = page.get('properties', {})
        if properties:
            print("\nProperties:")
            for key, value in properties.items():
                print(f"  - {key}: {value.get('type', 'unknown type')}")
        print(f"{'='*60}\n")
