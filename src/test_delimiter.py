import unittest
from textnode import TextNode, TextType
from textnode import text_node_to_html_node
from inline_markdown import BlockType
from inline_markdown import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link, markdown_to_blocks, block_to_block_type, markdown_to_html_node
from inline_markdown import text_to_textnodes

class TestTextNode(unittest.TestCase):
    def test_plain(self):
        node = TextNode("Fresh bread today", TextType.plain_type)
        split_list = split_nodes_delimiter([node], "**", TextType.bold_type)
        self.assertEqual([node], split_list)
        
    def test_code(self):
        node = TextNode("This is text with a `code block` word", TextType.plain_type)
        split_list = split_nodes_delimiter([node], "`", TextType.code_type)
        expected = [
            TextNode("This is text with a ", TextType.plain_type),
            TextNode("code block", TextType.code_type),
            TextNode(" word", TextType.plain_type),
        ]
        self.assertEqual(expected, split_list)
    
    def test_bold(self):
        node = TextNode("This is text with a **bold n** word", TextType.plain_type)
        split_list = split_nodes_delimiter([node], "**", TextType.bold_type)
        expected = [
            TextNode("This is text with a ", TextType.plain_type),
            TextNode("bold n", TextType.bold_type),
            TextNode(" word", TextType.plain_type),
        ]
        self.assertEqual(expected, split_list)
    
    
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)
        
    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertListEqual([("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")], matches)

    def test_split_nodes_images(self):
        node = TextNode(
        "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
        TextType.plain_type,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
        [
            TextNode("This is text with an ", TextType.plain_type),
            TextNode("image", TextType.image_type, "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" and another ", TextType.plain_type),
            TextNode("second image", TextType.image_type, "https://i.imgur.com/3elNhQu.png"),
        ],
        new_nodes,
    )
    
    def test_split_nodes_links(self):
        node = TextNode(
                "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
                TextType.plain_type,
                )
        actual_split_nodes_links = split_nodes_link([node])
        expected = [
            TextNode("This is text with a link ", TextType.plain_type),
            TextNode("to boot dev", TextType.link_type, "https://www.boot.dev"),
            TextNode(" and ", TextType.plain_type),
            TextNode(
                "to youtube", TextType.link_type, "https://www.youtube.com/@bootdotdev"
            ),
        ]
        self.assertListEqual(actual_split_nodes_links, expected)
        
    def test_text_to_textnodes(self):
        # node = TextNode(
        #         "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)",
        #         TextType.plain_type,
        # )
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        actual_text_to_textnodes = text_to_textnodes(text)
        expected = [
            TextNode("This is ", TextType.plain_type),
            TextNode("text", TextType.bold_type),
            TextNode(" with an ", TextType.plain_type),
            TextNode("italic", TextType.italic_type),
            TextNode(" word and a ", TextType.plain_type),
            TextNode("code block", TextType.code_type),
            TextNode(" and an ", TextType.plain_type),
            TextNode("obi wan image", TextType.image_type, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.plain_type),
            TextNode("link", TextType.link_type, "https://boot.dev"),
        ]
        self.assertEqual(actual_text_to_textnodes, expected)
        
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
        """
        blocks = markdown_to_blocks(md)
        print(blocks)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )
    def test_block_to_block_type_paragraph(self):
        str = "This is **bolded** paragraph"
        block_type = block_to_block_type(str)
        self.assertEqual(BlockType.PARAGRAPH, block_type)
        
    def test_block_to_block_type_unordered_list(self):
        str = "- This is a list\n- with items"
        block_type = block_to_block_type(str)
        self.assertEqual(BlockType.UNORDERED_LIST, block_type)
    
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )
        
        
                
    
if __name__ == "__main__":
    unittest.main()