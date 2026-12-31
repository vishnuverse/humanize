from humanize import intcomma


def test_signed_csv_amounts():
    for value in ("-1234", "-1,234", "-12345678901234567890", "+1234", "0"):
        assert intcomma(value) == intcomma(int(value.replace(",", "")))
