class ComplianceContext:

    def __init__(self):

        self.docspec = {}

        self.xml = {}

        self.pdf = {}

    def to_dict(self):

        return {

            "docspec": self.docspec,

            "xml": self.xml,

            "pdf": self.pdf

        }