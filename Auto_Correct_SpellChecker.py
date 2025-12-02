from spellchecker import SpellChecker

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper


def Auto_Correct(word):
    mySpellChecker = SpellChecker()
    return mySpellChecker.correction(word)
