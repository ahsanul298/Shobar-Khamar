from behave import given, then, when

from pages.home_page import EXPECTED_SECTIONS


@given("I open the Bengali Shobar Khamar homepage")
def open_homepage(context):
    context.home_page.open()


@then("the page title identifies Shobar Khamar")
def verify_page_title(context):
    assert "Shobar Khamar" in context.home_page.title


@then("the document language is Bengali")
def verify_document_language(context):
    language = context.home_page.language
    assert language and language.lower().startswith("bn"), (
        f"Expected a Bengali language attribute, got {language!r}"
    )


@then("the main heading is visible")
def verify_main_heading(context):
    assert context.home_page.main_heading_is_visible()


@when("I load the homepage sections")
def load_homepage_sections(context):
    context.home_page.load_lazy_sections()
    context.section_headings = context.home_page.section_headings()


@then("the key homepage sections are present")
def verify_homepage_sections(context):
    missing = set(EXPECTED_SECTIONS) - context.section_headings
    assert not missing, f"Missing homepage sections: {sorted(missing)}"
