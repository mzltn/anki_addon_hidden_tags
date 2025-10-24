# vim: set foldmethod=indent:

import sys
import os

from aqt import gui_hooks, mw
from aqt.browser import ItemId, CellRow, Browser
from aqt.qt import QAction, QMenu

config = None

################################################################################
# functions                                                                    #
################################################################################
def _config_store():
    mw.addonManager.writeConfig(__name__, config)

def _config_load():
    global config
    config = mw.addonManager.getConfig(__name__)
    if "show_hidden_tags" not in config:
        config["show_hidden_tags"] = True
    _config_store()

def sort_tags(tags):
    fg = []
    bg = []
    hidden = []
    for tag in tags:
        if tag.startswith('__'):
            hidden += [tag]
        elif tag.startswith('~'):
            bg += [tag]
        else:
            fg += [tag]

    return (fg, bg, hidden)

################################################################################
# event handlers                                                               #
################################################################################
def on_browser_did_fetch_row(card_or_note_id: ItemId,
                             is_note: bool,
                             row: CellRow,
                             columns): # Sequence[str]
    if 'noteTags' not in columns:
        return
    tags_idx = columns.index('noteTags')
    if tags_idx is None:
        return

    tags_cell = row.cells[tags_idx]
    note = mw.col.get_note(card_or_note_id) if is_note else mw.col.get_card(card_or_note_id).note()
    note_tags = note.tags

    tags_fg, tags_bg, hidden = sort_tags(note_tags)
    tags_cell.text = ' '.join(tags_fg + tags_bg + (hidden if config["show_hidden_tags"] else []))


def on_browser_setup_menus(browser):
    def toggle_show_hidden_tags():
        config["show_hidden_tags"] = not config["show_hidden_tags"]
        _config_store()
        browser.search()
    menu = browser.menuBar().findChild(QMenu, 'menuqt_accel_view')
    action = QAction("Show Hidden Tags", browser)
    action.setCheckable(True)
    action.setChecked(config["show_hidden_tags"])
    action.triggered.connect(toggle_show_hidden_tags)
    menu.addAction(action)

################################################################################
# init                                                                         #
################################################################################
_config_load()
gui_hooks.browser_did_fetch_row.append(on_browser_did_fetch_row)
gui_hooks.browser_menus_did_init.append(on_browser_setup_menus)

