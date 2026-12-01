from behave import then, when

from pages.navigation_page import EXPECTED_PUBLIC_LINKS


@when("I inspect the public homepage links")
def inspect_homepage_links(context):
    context.homepage_link_labels = context.navigation_page.labels()


@then("every homepage link has a destination")
def verify_link_destinations(context):
    missing = context.navigation_page.missing_destinations()
    assert not missing, f"Homepage links without destinations: {missing}"


@then("the expected public navigation labels are present")
def verify_public_navigation_labels(context):
    missing = set(EXPECTED_PUBLIC_LINKS) - context.homepage_link_labels
    assert not missing, f"Missing public navigation labels: {sorted(missing)}"


@then("some links point to the Shobar Khamar website")
def verify_internal_links(context):
    internal_links = context.navigation_page.internal_links()
    assert internal_links, "No links point to the Shobar Khamar website"
