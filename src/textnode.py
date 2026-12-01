from enum import Enum
from htmlnode import LeafNode

class TextType(Enum):
    plain_type = "plain"
    bold_type = "bold"
    italic_type = "italic"
    code_type = "code"
    link_type = "link"
    image_type = "image"

class TextNode:
    def __init__(self, TEXT, TEXT_TYPE, URL=None):
        self.text = TEXT
        self.text_type = TEXT_TYPE
        self.url = URL
    
    def __eq__(self, other):
        if not isinstance(other, TextNode):
            return False
        if other.text == self.text and other.text_type == self.text_type and other.url == self.url:
            return True
        else:
            return False
        
    def __repr__(self) -> str:
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"
    
def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    if text_node.text_type == None:
        raise Exception("Invalid Text Type")
    match text_node.text_type:
        case TextType.plain_type:
            return LeafNode(None, text_node.text)
        case TextType.bold_type:
            return LeafNode("b", text_node.text)
        case TextType.italic_type:
            return LeafNode("i", text_node.text)
        case TextType.code_type:
            return LeafNode("code", text_node.text)
        case TextType.link_type:
            return LeafNode("a", text_node.text, {"href": text_node.url})
        case TextType.image_type:
            return LeafNode("img", "",{"src": text_node.url, "alt": text_node.text})
                
        