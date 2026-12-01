import unittest
from textnode import TextNode, TextType
from textnode import text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.bold_type, "https://www.boot.dev")
        node2 = TextNode("This is a text node", TextType.bold_type, "https://www.boot.dev")
        self.assertEqual(node, node2)
        
    def test_neq(self):
        node = TextNode("This is a text node", TextType.bold_type, "https://www.boot.dev")
        node2 = TextNode("This is a text node", TextType.italic_type, "https://www.boot.dev")
        self.assertNotEqual(node, node2)
    
    def test_url(self):
        node = TextNode("This is a text node", TextType.bold_type, "https://www.boot.dev")
        node2 = TextNode("This is a text node", TextType.bold_type, None)
        self.assertNotEqual(node, node2)

    def test_text(self):
        node = TextNode("This is a text node", TextType.plain_type)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")
if __name__ == "__main__":
    unittest.main()