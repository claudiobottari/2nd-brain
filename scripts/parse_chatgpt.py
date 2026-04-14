import json
import os
import glob
import re

def process_chatgpt_exports(input_folder, output_folder):
    # Create the output directory if it doesn't exist
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        
    # Find all .json files in the specified input folder
    json_files = glob.glob(os.path.join(input_folder, "*.json"))
    
    if not json_files:
        print(f"No JSON files found in {input_folder}")
        return

    processed_count = 0

    for file_path in json_files:
        print(f"Processing {file_path}...")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                print(f"Error reading {file_path}. Skipping.")
                continue
                
        # Handle cases where the export is a single dictionary or a list of conversations
        conversations = data if isinstance(data, list) else [data]
            
        for conversation in conversations:
            # 1. Get the title and sanitize it to create a safe file name
            title = conversation.get('title') or 'Untitled_Conversation'
            safe_title = re.sub(r'[^\w\s-]', '', title).strip().replace(' ', '_')
            if not safe_title:
                safe_title = conversation.get('conversation_id', 'unknown_id')
                
            mapping = conversation.get('mapping', {})
            current_node_id = conversation.get('current_node')
            
            # 2. Reconstruct the active conversation path
            path = []
            node_id = current_node_id
            
            # Walk backwards from the last message to the root
            while node_id:
                node = mapping.get(node_id)
                if not node:
                    break
                path.append(node)
                node_id = node.get('parent')
                
            # Reverse to make it chronological (oldest to newest)
            path.reverse()
            
            # 3. Format as Markdown
            md_content = f"# {title}\n\n"
            has_messages = False
            
            for node in path:
                message = node.get('message')
                if not message:
                    continue
                    
                author = message.get('author', {})
                role = author.get('role', 'unknown').capitalize()
                
                content = message.get('content', {})
                content_type = content.get('content_type', '')
                
                # Extract text based on how the content is formatted
                if content_type == 'text':
                    parts = content.get('parts', [])
                    text = "".join(str(p) for p in parts if p)
                    if text.strip():
                        md_content += f"### **{role}**\n\n{text}\n\n---\n\n"
                        has_messages = True
                        
                elif content_type == 'code':
                    text = content.get('text', '')
                    if text.strip():
                        md_content += f"### **{role} (Code Output)**\n\n```\n{text}\n```\n\n---\n\n"
                        has_messages = True

            # 4. Save to a markdown file
            if has_messages:
                output_file = os.path.join(output_folder, f"{safe_title}.md")
                
                # Prevent overwriting if two conversations have the exact same title
                counter = 1
                while os.path.exists(output_file):
                    output_file = os.path.join(output_folder, f"{safe_title}_{counter}.md")
                    counter += 1
                    
                with open(output_file, 'w', encoding='utf-8') as out_f:
                    out_f.write(md_content)
                
                processed_count += 1

    print(f"\nDone! Successfully processed {processed_count} conversations into '{output_folder}'.")

# ==========================================
# CONFIGURATION
# ==========================================
# Set your folder paths here:
INPUT_DIR = './chatgpt'   # Folder containing your .json files
OUTPUT_DIR = './markdown_conversations' # Folder where the .md files will be saved

if __name__ == "__main__":
    process_chatgpt_exports(INPUT_DIR, OUTPUT_DIR)