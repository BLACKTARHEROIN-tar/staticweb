class HTMLNode:
    def __init__(self, TAG=None, VALUE=None, CHILDREN=None, PROPS=None):
        self.tag = TAG
        self.value = VALUE
        self.children = CHILDREN
        self.props = PROPS
    
    def to_html(self):
        raise NotImplementedError
        
    def props_to_html(self) -> str:
        # href = ""
        # target = ""
        result = ""
        if self.props == None:
            return ""
        for key, value in self.props.items():
            temp = f'{key}="{value}"'
            result += " " + temp 
            # if key == "href":
            #     href += f'href="{value}"'
            #     result += href
            # if key == "target":
            #     target += value
        return result
        
    def __repr__(self):
         return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"
     
    
class LeafNode(HTMLNode):
    def __init__(self, TAG, VALUE, PROPS=None):
        super().__init__(TAG, VALUE, None, PROPS)
    
    def props_to_html(self):
        return super().props_to_html()
    
    def to_html(self):
        
        if self.value == None:
            raise ValueError
        if self.tag == None:
            return self.value
        if self.props == None:
            return f'<{self.tag}>{self.value}</{self.tag}>'
        Props = self.props_to_html()
        return f'<{self.tag}{Props}>{self.value}</{self.tag}>'

    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"
    
class ParentNode(HTMLNode):
    def __init__(self, TAG, CHILDREN, PROPS=None):
        super().__init__(TAG, None, CHILDREN, PROPS)
        
    def to_html(self):
        if not self.tag:
            raise ValueError
        result2 = "" 
        if not self.children:
            raise ValueError
        for leaf in self.children:
            result2 += leaf.to_html()
            
        result = f'<{self.tag}>{result2}</{self.tag}>' 
        return result