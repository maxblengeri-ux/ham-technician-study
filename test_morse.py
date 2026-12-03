from morse import encode, decode


def test_round_trip():
    for text in ["CQ CQ DE TEST", "HELLO WORLD 73", "WHAT?"]:
        assert decode(encode(text)) == text


def test_known():
    assert encode("SOS") == "... --- ..."
