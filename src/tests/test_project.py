from src.project import sanitize_description


def test_parentheses_and_fragment_stay_in_link():
    markdown = (
        "[attachment](https://pzwiki.net/wiki/"
        "Attachment_(scripts)#Attachment_Points)"
    )
    assert sanitize_description(markdown) == (
        "`attachment <https://pzwiki.net/wiki/Attachment_(scripts)#Attachment_Points>`_"
    )


def test_multiple_links_and_already_wrapped_destination():
    markdown = (
        "[first](https://example.com/a_(b)#section) "
        "[second](<https://example.com/c_(d)#section>)"
    )
    assert sanitize_description(markdown) == (
        "`first <https://example.com/a_(b)#section>`_ "
        "`second <https://example.com/c_(d)#section>`_"
    )


def test_link_title_is_not_included_in_destination():
    result = sanitize_description(
        '[link](https://example.com/a_(b)#section "Example title")'
    )
    assert 'href="https://example.com/a_(b)#section"' in result
    assert 'title="Example title"' in result
