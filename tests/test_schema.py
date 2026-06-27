from src.schemas import BookMaster, BookClassified, BookInterpretation, ParadigmEdge


def test_book_master_schema():
    book = BookMaster(
        id="1",
        series="岩波新書",
        title="テスト",
    )
    assert book.id == "1"
    assert book.title == "テスト"


def test_book_classified_schema():
    book = BookClassified(
        id="1",
        title="テスト",
        confidence_1_5=3,
    )
    assert book.confidence_1_5 == 3


def test_paradigm_edge_schema():
    edge = ParadigmEdge(
        edge_id="e_1_2",
        source_id="1",
        target_id="2",
        relation_type="influence",
        confidence_1_5=3,
    )
    assert edge.weight_1_5 is None
