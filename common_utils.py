from fasthtml.common import *
from monsterui.all import *

def pageHeader(title):
    return H1(title, cls="text-3xl font-bold tracking-tight")

def get_nav():
    return Div(
        DivHStacked(
            A("Home", href="/", cls="nav-link hover:no-underline"),
            A("Add an Entry", href="/journal_entry", cls="nav-link hover:no-underline"),
            A("Settings", href="/settings", cls="nav-link hover:no-underline"),
            cls="gap-2" 
        ),
        cls="mt-4"
    )

def getHeader(page_title):
    return Div(
        Div(
            pageHeader(page_title),
            get_nav(),
            cls="max-w-6xl mx-auto"
        ),
        cls="bg-primary p-6 text-white header-shadow"
    )
