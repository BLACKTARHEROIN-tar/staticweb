import os
from inline_markdown import markdown_to_html_node
from htmlnode import HTMLNode
from pathlib import Path

def extract_title(markdown):
    splitted_markdown = markdown.splitlines()
    for element in splitted_markdown:
        if element.startswith("# "):
            new_element = element[2:].strip()
            return new_element
    raise Exception("No Header found")

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using{template_path}")
    with open(from_path, "r", encoding="utf-8") as file1:
        saved_from_file = file1.read()
        file1.close()
        
    with open(template_path, "r", encoding="utf-8") as file2:
        saved_template_file = file2.read()
        file2.close()
    
    html_string = markdown_to_html_node(saved_from_file)
    convereted_html_string = html_string.to_html()
    title = extract_title(saved_from_file)
    
    titled_added = saved_template_file.replace("{{ Title }}", title)
    content_added = titled_added.replace("{{ Content }}", convereted_html_string)
    href_added = content_added.replace('href="/', f'href="{basepath}')
    src_added = href_added.replace('src="/', f'src="{basepath}')
    
    if not os.path.exists(dest_path):
        os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, "w", encoding="utf-8") as file3:
        file3.write(src_added)
        
def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    list_in_dir = os.listdir(dir_path_content)
    for object in list_in_dir:
        content_full_path = os.path.join(dir_path_content, object)
        dest_full_path = os.path.join(dest_dir_path, object)
        new_path = Path(dest_full_path).with_suffix(".html")
        if os.path.isfile(content_full_path):
            generate_page(content_full_path, template_path, new_path, basepath)
        else:
            generate_pages_recursive(content_full_path, template_path, dest_full_path, basepath)
            
    
    