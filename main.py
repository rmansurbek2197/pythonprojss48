class MarkdownParser:
    def __init__(self, text):
        self.text = text
        self.html = ""

    def parse(self):
        self.parse_headings()
        self.parse_bold()
        self.parse_italic()
        self.parse_links()
        self.parse_paragraphs()
        return self.html

    def parse_headings(self):
        lines = self.text.split("\n")
        for i, line in enumerate(lines):
            if line.startswith("#"):
                level = line.find(" ")
                self.html += f"<h{level}>{line[level+1:]}</h{level}>"
            else:
                self.text = "\n".join(lines[i:])
                break

    def parse_bold(self):
        self.html = self.html.replace("**", "<b>")
        self.html = self.html.replace("**", "</b>")

    def parse_italic(self):
        self.html = self.html.replace("*", "<i>")
        self.html = self.html.replace("*", "</i>")

    def parse_links(self):
        import re
        self.html = re.sub(r"\[(.*?)\]\((.*?)\)", r"<a href='\2'>\1</a>", self.html)

    def parse_paragraphs(self):
        lines = self.text.split("\n")
        for line in lines:
            self.html += f"<p>{line}</p>"

def markdown_to_html(text):
    parser = MarkdownParser(text)
    return parser.parse()