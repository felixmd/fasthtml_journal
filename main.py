from fasthtml.common import *
from monsterui.all import *
from datetime import datetime
from db_service import get_db
from common_utils import getHeader
from pages.home import get_home_route

# Initialize database
entries = get_db()

# Initialize app
app, rt = fast_app(hdrs=(
    Theme.blue.headers(mode='light'),
    ScriptX('calendar.js'),
    StyleX('styles.css')
))

# Register home route
index = get_home_route(entries)
rt('/')(index)

@rt("/journal_entry")
def journal_entry():
    return Title("Add a Journal"), Container(
        getHeader("Felix Journals"),
        Div(
            Grid(
                DivCentered(
                    H3("Add a Journal Entry", cls="text-2xl font-semibold"),
                    P("Please fill out the form completely", cls=TextPresets.muted_sm + " mt-2"),
                    cls="p-6"
                ),
                Div(
                    Form(hx_post='/add_entry', hx_target='#form-message', cls='space-y-6')(
                        Div(
                            FormLabel("Date & Time", cls="font-medium text-gray-700"),
                            Div(
                                Input(id="j_datetime", type="datetime-local", 
                                      value=datetime.now().strftime("%Y-%m-%dT%H:%M"), 
                                      cls="pr-10 w-full rounded-md border-gray-300 shadow-sm focus:border-primary focus:ring-primary"),
                                UkIcon("calendar", height=20, cls="absolute right-3 top-1/2 -translate-y-1/2 text-gray-400"),
                                cls="relative"
                            )
                        ),
                        LabelInput(label="Title", id="j_title", 
                                   cls="w-full rounded-md border-gray-300 shadow-sm focus:border-primary focus:ring-primary"),
                        Div(
                            FormLabel("What is exciting?", cls="font-medium text-gray-700"),
                            TextArea(id="j_contents", rows="6", 
                                     cls="w-full rounded-md border-gray-300 shadow-sm focus:border-primary focus:ring-primary")
                        ),
                        DivCentered(
                            Button("Submit Entry", 
                                   cls=ButtonT.primary + " rounded-lg px-6 py-2.5 font-medium shadow-sm hover:shadow transition-shadow")
                        ),
                        Div(id='form-message', cls='mt-4 text-center'),
                    ),
                    cls="content-card bg-white p-8 rounded-lg max-w-2xl mx-auto"
                ),
                cls="p-6"
            ),
            cls="bg-gray-50 min-h-screen"
        )
    )

@rt("/add_entry")
def post(j_datetime: str, j_title: str, j_contents: str):
    entries.insert(datetime=j_datetime, title=j_title, contents=j_contents)
    return Div(
        P("✅ Entry saved successfully!", cls="text-green-600 font-medium"),
        cls="p-4 bg-green-50 rounded-lg"
    )

@rt("/delete_entry/{id}")
def delete(id: int):
    entries.delete(id)
    return ""

serve()
