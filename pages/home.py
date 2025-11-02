from fasthtml.common import *
from monsterui.all import *
from common_utils import getHeader

def get_home_route(entries):
    def index():
        # Get all entries, ordered by most recent first
        all_entries = entries(order_by='datetime DESC', limit=10)
        
        # Create entry cards
        entry_cards = []
        for entry in all_entries:
            if len(entry.contents) > 100:
                # Long entry - use accordion with delete button
                entry_cards.append(
                    Div(
                        DivFullySpaced(
                            Div(
                                P(entry.title, cls="font-medium"),
                                P(entry.datetime, cls="text-sm text-gray-500"),
                            ),
                            Button("Delete", 
                                hx_delete=f'/delete_entry/{entry.id}',
                                hx_target=f'#entry-{entry.id}',
                                hx_swap='outerHTML',
                                cls="text-red-600 hover:text-red-800 text-sm")
                        ),
                        P(entry.contents[:100] + "...", cls="text-sm text-gray-600 mt-2"),
                        Ul(
                            AccordionItem("Read more", P(entry.contents, cls="text-sm text-gray-600 mt-2")),
                            **{'uk-accordion': True}
                        ),
                        id=f'entry-{entry.id}',
                        cls="content-card bg-white p-4 rounded-lg mb-3"
                    )
                )
            else:
                # Short entry - regular card
                entry_cards.append(
                    Div(
                        DivFullySpaced(
                            Div(
                                P(entry.title, cls="font-medium"),
                                P(entry.datetime, cls="text-sm text-gray-500"),
                            ),
                            Button("Delete", 
                                   hx_delete=f'/delete_entry/{entry.id}',
                                   hx_target=f'#entry-{entry.id}',
                                   hx_swap='outerHTML',
                                   cls="text-red-600 hover:text-red-800 text-sm")
                        ),
                        P(entry.contents, cls="text-sm text-gray-600 mt-2"),
                        id=f'entry-{entry.id}',
                        cls="content-card bg-white p-4 rounded-lg mb-3"
                    )
                )
        
        return Title("Personal Journal"), Container(
            getHeader("Felix Journals"),
            Div(
                Grid(
                    Div(
                        H3("My Latest Notes", cls="text-2xl font-semibold mb-4"),
                        Div(
                            *entry_cards if entry_cards else [
                                Div(P("No entries yet", cls="text-gray-600"), 
                                    cls="content-card bg-white p-4 rounded-lg")
                            ]
                        )
                    ),
                    cls="p-6"
                ),
                cls="bg-gray-50 min-h-screen"
            )
        )
    
    return index
