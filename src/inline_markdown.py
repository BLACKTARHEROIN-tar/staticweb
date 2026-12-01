from textnode import TextNode, TextType, text_node_to_html_node
import re
from enum import Enum
from htmlnode import HTMLNode, ParentNode, LeafNode


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"   


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_list = []
    for node in old_nodes:
        if node.text_type != TextType.plain_type:
            new_list.append(node)
        else:
            phrases = node.text.split(delimiter)
            list_of_phrases = list(enumerate(phrases))
            if len(list_of_phrases) % 2 != 0:
                for index, phrase in list_of_phrases:
                    if phrase != "":
                        if index % 2 != 0:
                            new_list.append(TextNode(phrase, text_type))
                        else:
                            new_list.append(TextNode(phrase, TextType.plain_type))
            else:
                raise Exception("Unclosed Text Type")
            
    return new_list            


def extract_markdown_images(text):
    results = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)",text)
    return results

def extract_markdown_links(text):
    results = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return results
    
def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_list = []
    for node in old_nodes:
        if node.text_type != TextType.plain_type:
            new_list.append(node)
        else:
            images = extract_markdown_images(node.text)
            if images != []:
                remaining_text = node.text
                for text, link in images:
                    before_url, after_url = remaining_text.split(f"![{text}]({link})",1)
                    if before_url != "":
                        new_list.append(TextNode(before_url, TextType.plain_type))
                    new_list.append(TextNode(text, TextType.image_type, link))
                    remaining_text = after_url
                if remaining_text != "":
                    new_list.append(TextNode(remaining_text, TextType.plain_type))
            else:
                new_list.append(node)
                continue
    return new_list            
    
    

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_list = []
    for node in old_nodes:
        if node.text_type != TextType.plain_type:
            new_list.append(node)
        else:
            images = extract_markdown_links(node.text)
            if images != []:
                remaining_text = node.text
                for text, link in images:
                    before_url, after_url = remaining_text.split(f"[{text}]({link})",1)
                    if before_url != "":
                        new_list.append(TextNode(before_url, TextType.plain_type))
                    new_list.append(TextNode(text, TextType.link_type, link))
                    remaining_text = after_url
                if remaining_text != "":
                    new_list.append(TextNode(remaining_text, TextType.plain_type))
            else:
                new_list.append(node)
                continue
    return new_list   

def text_to_textnodes(text):
    node = TextNode(text, TextType.plain_type)
    bold_nodes = split_nodes_delimiter([node],"**" , TextType.bold_type)
    italic_nodes = split_nodes_delimiter(bold_nodes,"_", TextType.italic_type)
    code_nodes = split_nodes_delimiter(italic_nodes, "`", TextType.code_type)
    return split_nodes_image(split_nodes_link(code_nodes))

def text_to_children(text):
    textnodes = text_to_textnodes(text)
    result = []
    for node in textnodes:
        html = text_node_to_html_node(node)
        result.append(html)
    return result
                


def markdown_to_blocks(markdown):
    result = []
    md_split = markdown.split("\n\n")
    for dirty_block in md_split:
        no_space_block = dirty_block.strip()
        clean_block = no_space_block.lstrip("\n")
        if clean_block != "":
            result.append(clean_block)
    return result


def block_to_block_type(block):
    lines = block.split("\n")

    if re.match(r"^#{1,6} ", block):
        return BlockType.HEADING
    if len(lines) > 1 and lines[0].startswith("```") and lines[-1].startswith("```"):
        return BlockType.CODE
    if block.startswith(">"):
        for line in lines:
            if not line.startswith(">"):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    if block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.UNORDERED_LIST
    if block.startswith("1. "):
        i = 1
        for line in lines:
            if not line.startswith(f"{i}. "):
                return BlockType.PARAGRAPH
            i += 1
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH

def markdown_to_html_node(markdown):
    result = []
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        block_type = block_to_block_type(block)
        match block_type:
            case BlockType.UNORDERED_LIST:
                local_result = []
                lines = block.split("\n")
                for line in lines:
                    prefix_removed = line.removeprefix("- ")
                    children = text_to_children(prefix_removed)
                    parent = ParentNode("li", children)
                    local_result.append(parent)
                result.append(ParentNode("ul", local_result))        
            case BlockType.PARAGRAPH:
                parsed_block = block.replace("\n"," ")
                children = text_to_children(parsed_block)
                parent = ParentNode("p", children)
                result.append(parent)
            case BlockType.ORDERED_LIST:
                local_result = []
                lines = block.split("\n")
                for line in lines:
                    prefix_removed = line.split(". ",1)
                    children = text_to_children(prefix_removed[1])
                    parent = ParentNode("li", children)
                    local_result.append(parent)
                result.append(ParentNode("ol", local_result)) 
            case BlockType.QUOTE:
                lines = block.split("\n")
                local_result = []
                for line in lines:
                    clean_line = line.removeprefix(">").strip()
                    local_result.append(clean_line)
                clean_block = "\n".join(local_result)
                children = text_to_children(clean_block)
                parent = ParentNode("blockquote", children)
                result.append(parent)
            case BlockType.CODE:
                sliced_block = block.splitlines(keepends=True)
                text = "".join(sliced_block[1:-1])
                labeled_block = TextNode(text, TextType.code_type)
                html_node = text_node_to_html_node(labeled_block)
                labeled_node = ParentNode("pre", [html_node])
                result.append(labeled_node)
            case BlockType.HEADING:
                prefix_removed = block.split(" ",1)
                heading_count = prefix_removed[0].count("#")
                children = text_to_children(prefix_removed[1])
                result.append(ParentNode(f"h{heading_count}", children)) 
    return ParentNode("div", result)
                
        
    