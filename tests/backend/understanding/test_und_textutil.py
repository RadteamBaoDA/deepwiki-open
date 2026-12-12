from api.services.wiki.understanding.textutil import (ident_words, text_words, norm_name, stem,
    jaccard, overlap, bm25_scores, STOPWORDS)

def test_words():
    assert ident_words("shouldRejectWhenStockEmpty") == ["should", "reject", "when", "stock", "empty"]
    assert ident_words("OrderService.approve") == ["order", "service", "approve"]
    assert ident_words("customer_name") == ["customer", "name"]
    assert ident_words("HTTPServer") == ["http", "server"]
    assert text_words("Duyệt đơn!") == ["duyệt", "đơn"]

def test_norm_and_stem():
    assert norm_name("Đơn Hàng") == "don hang"
    assert norm_name("Orders") == "order"
    assert [stem(w) for w in ["approved", "approve", "orders", "pending", "is"]] == ["approv", "approv", "order", "pend", "is"]
    assert "reject" in STOPWORDS and "stock" not in STOPWORDS

def test_similarity():
    assert jaccard(set(), set()) == 0.0
    assert jaccard({"a", "b"}, {"b", "c"}) == 1 / 3
    assert overlap({"stock", "empty"}, {"stock", "order", "insufficient"}) == 0.5
    s = bm25_scores(["stock"], [["stock", "order"], ["order"]])
    assert s[0] > 0 and s[1] == 0
