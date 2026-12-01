from textnode import TextNode, TextType
import os
import shutil
import sys
from gencontent import generate_page, generate_pages_recursive

def main():
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    text = "This is some anchor text"
    text_type = TextType.bold_type
    url = "https://www.boot.dev"
    result = TextNode(text, text_type, url)
    print(result)
    static_directory = "static"
    docs_directory = "docs"
    if os.path.exists(docs_directory):
        shutil.rmtree(docs_directory)
        if not os.path.exists(static_directory):
            os.makedirs(static_directory)
    Copy_static(static_directory, docs_directory)
    generate_pages_recursive("content", "template.html", "docs", basepath)
    
def Copy_static(source_folder, destination_folder):

    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)
    for name in os.listdir(source_folder):
        destination_path = os.path.join(destination_folder, name)
        source_path = os.path.join(source_folder, name)
        if os.path.isfile(os.path.join(source_folder, name)):
            print(f"Source: {source_path} \n Destination: {destination_path}")
            print(shutil.copy(source_path, destination_path))
        else:
            Copy_static(os.path.join(source_folder, name), destination_path)
            



if __name__ == "__main__":
    main()
    
    