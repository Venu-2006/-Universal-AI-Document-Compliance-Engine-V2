class DocumentModel:

    def __init__(self):

        self.header = {}

        self.footer = {}

        self.sections = []

        self.tables = []

        self.images = []

        self.paragraphs = []

        self.text = ""

        self.layout = {}

        self.formatting = {}

    def to_dict(self):

        return {

            "header": self.header,

            "footer": self.footer,

            "sections": self.sections,

            "tables": self.tables,

            "images": self.images,

            "paragraphs": self.paragraphs,

            "text": self.text,

            "layout": self.layout,

            "formatting": self.formatting

        }