from src.document_loader import load_uploaded_file

def test_txt_loader():
    pages = load_uploaded_file("sample.txt", b"Hello RAG")
    assert len(pages) == 1
    assert pages[0]["text"] == "Hello RAG"
    assert pages[0]["page"] is None

def test_empty_txt_rejected():
    try:
        load_uploaded_file("empty.txt", b"   ")
        assert False, "Expected ValueError"
    except ValueError:
        assert True
