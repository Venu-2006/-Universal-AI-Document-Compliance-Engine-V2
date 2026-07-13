class ComplianceModel:

    def __init__(self):

        self.metadata = {}

        self.header = {}

        self.footer = {}

        self.branding = {}

        self.formatting = {}

        self.layout = {}

        self.xml_mapping = {}

        self.conditions = []

        self.sections = []

        self.tables = []

        self.images = []

    def to_dict(self):

        return {

            "metadata": self.metadata,

            "header": self.header,

            "footer": self.footer,

            "branding": self.branding,

            "formatting": self.formatting,

            "layout": self.layout,

            "xml_mapping": self.xml_mapping,

            "conditions": self.conditions,

            "sections": self.sections,

            "tables": self.tables,

            "images": self.images

        }