import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_repr(self):
        node = HTMLNode("p","So it be",[],{
        "href": "https://www.google.com",
        "target": "_blank",
        })

        self.assertEqual(repr(node), "HTMLNode(p, So it be, [], {'href': 'https://www.google.com', 'target': '_blank'})")
        
    def test_props_to_html(self):
        node = HTMLNode("p","So it be",[],{
                "href": "https://www.google.com",
                "target": "_blank",
                })
        str1 = node.props_to_html()
        node2 = HTMLNode("p","So it be",[],{
                "href": "https://www.google.com",
                "target": "_blank",
                })
        str2 = node2.props_to_html()
        self.assertEqual(str1, str2)
    
    def test_children(self):
        node = HTMLNode("p","So it be",[],{
                "href": "https://www.google.com",
                "target": "_blank",
                })
        node2 = HTMLNode("p","So it be",None,{
                "href": "https://www.google.com",
                "target": "_blank",
                })
        self.assertNotEqual(node, node2)
        
    def test_leaf_to_html_p(self):  
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_with_prop(self):
        node = LeafNode("p", "Hello World!",{
                "href": "https://www.google.com",
                "target": "_blank"
                })
        self.assertEqual(node.to_html(), '<p href="https://www.google.com" target="_blank">Hello World!</p>')

    def test_leaf_repr(self):    
        node = LeafNode("p", "So it be",{
        "href": "https://www.google.com",
        "target": "_blank",
        })

        self.assertEqual(repr(node), "LeafNode(p, So it be, {'href': 'https://www.google.com', 'target': '_blank'})")
        
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
                parent_node.to_html(),
                "<div><span><b>grandchild</b></span></div>",
        )    
                
if __name__ == "__main__":
    unittest.main()