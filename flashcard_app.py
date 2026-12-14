from flashcard_db import Card,Deck,CardManager


class FlashCardApp:
  def __init__(self):
    self.manager = CardManager()
  def menu(self):
    print("commands:")
    print("0. Exit")
    print("1. Create Deck")
    print("2. Add Card to Deck")
    print("3. Review Due Cards")
    print("4. View Decks ")
    print("5. Study all in Deck")
    
  def execute(self):
    self.menu()
    while True:
      command = int(input("command: "))
      if command == 0:
        self.manager.close()
        break
      elif command == 1:
        name = input("name: ")
        if self.manager.create_deck(name):
          print("Deck has been added.")
      elif command == 2:
        decks = self.manager.get_all_decks()
        if not decks:
          print("No decks yet.")
        else:
          for index, deck in enumerate(decks, start=1):
            print(f"[{index}] {deck}")
          deck_id = int(input("Deck: "))
          selected_deck = decks[deck_id-1]
          front = input("Question: ")
          back = input("Answer: ")
          self.manager.add_card(selected_deck.deck_id, front ,back)
      elif command == 3:
        decks = self.manager.get_all_decks()
        if not decks:
          print("No decks yet.")
        else:
          for index, deck in enumerate(decks, start=1):
            print(f"[{index}] {deck}")
          deck_id = int(input("Deck: "))
          selected_deck = decks[deck_id-1]
          cards = selected_deck.due_cards()
          for card in cards:
            print(card.question)
            input("")
            print(card.answer)
            ask = input("y/n: ")
            if ask.strip().lower() == "y":
              card.record_answer(True)
              self.manager.update_card(card)
            else:
              card.record_answer(False)
              self.manager.update_card(card)
      elif command == 4:
        decks = self.manager.get_all_decks()
        if not decks:
          print("No decks yet.")
        else:
          for index, deck in enumerate(decks, start=1):
            print(f"[{index}] {deck}")
      elif command == 5:
        decks = self.manager.get_all_decks()
        if not decks:
          print("No decks yet.")
        else:
          for index, deck in enumerate(decks, start=1):
            print(f"[{index}] {deck}")
            deck_id = int(input("Deck: "))
            selected_deck = decks[deck_id-1]
            cards = selected_deck.cards
            for card in cards:
              print(card.question)
              input("")
              print(card.answer)
      else:
        self.menu()


          


if __name__ == "__main__":
  l = FlashCardApp()
  l.execute()

        
        