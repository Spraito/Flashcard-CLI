CREATE TABLE IF NOT EXISTS decks(
  "id" INTEGER,
  "topic" TEXT NOT NULL UNIQUE,
  PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS cards(
  id INTEGER,
  "deck_id" INTEGER NOT NULL, 
  "question" TEXT NOT NULL,
  "answer" TEXT NOT NULL,
  "interval_days" INTEGER NOT NULL DEFAULT 1,
  "next_review_date" TEXT NOT NULL DEFAULT CURRENT_DATE,
  "times_reviewed" INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY("id"),
  FOREIGN KEY("deck_id") REFERENCES "decks"("id") ON DELETE CASCADE
);