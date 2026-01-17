# Задание №3
import requests
from collections import defaultdict
from translate import Translator

# Задание №5

class TextAnalysis():   
    
    # Задание №1
    memory = defaultdict(list)

    def __init__(self, text, owner):

        # Задание №2
        TextAnalysis.memory[owner].append(self)

        self.text = text
        self.translation = self.__translate(self.text, "ru", "en")

        # Задание №6
        self.response = self.get_answer()

    
    def get_answer(self):
        # Задание №5
        qwestions = {'как тебя зовут' : "Я супер-крутой-бот и мое предназначение помогать тебе!",
                     "сколько тебе лет" : "Это слишком философский вопрос"}
        
        # Задание №6
        if self.text.lower() in qwestions.keys():
            self.response = qwestions[self.text.lower()]
            return self.response
        else:
            res = self.__translate("I don't know how to help", "en", "ru")
            return res

    def __translate(self, text, from_lang, to_lang):
        try:
            # Задание №4
            translator = Translator(from_lang=from_lang, to_lang=to_lang)
            result = translator.translate(text)
            return result
        except:
            return "Перевод не удался"