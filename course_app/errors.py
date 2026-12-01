class AppError(Exception):
    """Base error for the application."""


class DocumentNotFoundError(AppError):
    def __init__(self, doc_id: str) -> None:
        super().__init__(f"document not found: {doc_id!r}")
        self.doc_id = doc_id


class LLMError(AppError):
    """Base error for LLM failures."""


class LLMTimeoutError(LLMError):
    """Raised when the LLM takes too long to respond."""


def find_document(docs: dict[str, str], doc_id: str) -> str:
    try:
        return docs[doc_id]
    except KeyError as e:
        raise DocumentNotFoundError(doc_id) from e
