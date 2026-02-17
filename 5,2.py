class Report:
    def __init__(self):
        self.header = ""
        self.content = ""
        self.footer = ""

    def __str__(self):
        return f"--- REPORT ---\n{self.header}\n{self.content}\n{self.footer}\n--------------"

class IReportBuilder:
    def set_header(self, header): pass
    def set_content(self, content): pass
    def set_footer(self, footer): pass
    def get_report(self): pass

class HtmlReportBuilder(IReportBuilder):
    def __init__(self): self.report = Report()
    def set_header(self, header): self.report.header = f"<h1>{header}</h1>"
    def set_content(self, content): self.report.content = f"<p>{content}</p>"
    def set_footer(self, footer): self.report.footer = f"<footer>{footer}</footer>"
    def get_report(self): return self.report

class TextReportBuilder(IReportBuilder):
    def __init__(self): self.report = Report()
    def set_header(self, header): self.report.header = f"HEADER: {header}"
    def set_content(self, content): self.report.content = f"CONTENT: {content}"
    def set_footer(self, footer): self.report.footer = f"FOOTER: {footer}"
    def get_report(self): return self.report

class ReportDirector:
    def construct_report(self, builder: IReportBuilder):
        builder.set_header("Айлық қорытынды")
        builder.set_content("Барлық сатылымдар сәтті өтті.")
        builder.set_footer("Байланыс орталығы: 109")
        return builder.get_report()

# Тест
director = ReportDirector()
html_builder = HtmlReportBuilder()
text_builder = TextReportBuilder()

print(director.construct_report(html_builder))
print(director.construct_report(text_builder))
#Builder (Құрастырушы)