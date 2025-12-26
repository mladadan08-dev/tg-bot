from database.repository import replace_knowledge
from documentation.parser import parse_bitrix_docs


def update_knowledge(limit_pages=50):
    pages = parse_bitrix_docs(limit_pages)
    replace_knowledge("Bitrix24 API Docs", pages)
