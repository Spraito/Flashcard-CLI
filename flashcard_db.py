import sqlite3
from datetime import date, timedelta


class Card:
  def __init__(self, card_id: int, deck_id: int, question: str, answer: str, interval_days: int, next_review_date: str, times_reviewed: int):
    self.card_id = card_id
    self.deck_id = deck_id
    self.question = question
    self.answer = answer
    self.interval_days = interval_days
    self.next_review_date = str(next_review_date)
    self.times_reviewed = times_reviewed
  def record_answer(self, correct: bool):
    if correct:
      self.interval_days*=2
    else:
      self.interval_days=1
    self.next_review_date = str(date.today() + timedelta(days=self.interval_days))
    self.times_reviewed+=1

class Deck:
  def __init__(self, deck_id: int, topic: str):
    self.deck_id = deck_id
    self.topic = topic
    self.cards = []
  def add_card(self, card: Card):
    self.cards.append(card)
  def due_cards(self):
    return list(filter(lambda card: card.next_review_date<= str(date.today()), self.cards))
  def __str__(self):
    return f"{self.topic} | {len(self.cards)} cards"
    
class CardManager:
  def __init__(self):
    self.connect = sqlite3.connect("flashcard.db")
    self.cursor = self.connect.cursor()
    with open("schema.sql", "r") as f:
      self.cursor.executescript(f.read())
    self.cursor.execute("PRAGMA foreign_keys = ON;")
  def close(self):
    self.connect.close()
  def get_all_decks(self):
    deck_row = self.cursor.execute("""SELECT "id","topic" FROM "decks" ORDER BY "id" """).fetchall()
    decks = []
    for deck_id, topic in deck_row:
      deck = Deck(deck_id,topic)
      decks.append(deck)
      card_row = self.cursor.execute("""SELECT "id","deck_id","question","answer","interval_days", "next_review_date", "times_reviewed" FROM "cards" WHERE "deck_id" = ?""", (deck_id,)).fetchall()
      for card in card_row:
        deck.add_card(Card(card[0],card[1],card[2],card[3],card[4],card[5],card[6]))
      
    return decks

  def create_deck(self, name: str):
    try:
      self.cursor.execute("""INSERT INTO "decks"("topic") VALUES (?)""",(name,))
      return True
    except sqlite3.IntegrityError:
      print("Topic with the same name is already in decks.")
    self.connect.commit()

  def add_card(self, deck_id: int, front: str, back: str):
    self.cursor.execute("""INSERT INTO cards ("deck_id", "question", "answer") VALUES (?,?,?)""", (deck_id, front.strip(), back.strip()))
    print("Card has been added to deck.")
    self.connect.commit()

  def update_card(self, card:Card):
    self.cursor.execute("""UPDATE "cards" SET "interval_days" = ?, "next_review_date" = ? ,"times_reviewed" = ? WHERE "id" = ?""", (card.interval_days, str(card.next_review_date), card.times_reviewed, card.card_id))
    self.connect.commit()
  