import spacy
import random

# Load a pre-trained spaCy model (you might need to download it first)
# python -m spacy download en_core_web_sm
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Downloading en_core_web_sm model...")
    import subprocess
    subprocess.run(["python", "-m", "spacy", "download", "en_core_web_sm"])
    nlp = spacy.load("en_core_web_sm")

def extract_entities(text):
    """
    Extracts named entities (locations, organizations, persons) from text using spaCy.
    """
    doc = nlp(text)
    entities = []
    for ent in doc.ents:
        entities.append((ent.text, ent.label_))
    return entities

def generate_synthetic_news():
    """
    Generates a small synthetic news article for testing.
    """
    locations = ["Washington D.C.", "Beijing", "Moscow", "London", "Berlin", "Paris"]
    organizations = ["United Nations", "NATO", "European Union", "Kremlin", "White House"]
    persons = ["Joe Biden", "Vladimir Putin", "Xi Jinping", "Emmanuel Macron", "Olaf Scholz"]
    events = ["meeting", "summit", "agreement", "conflict", "negotiation"]

    location1 = random.choice(locations)
    location2 = random.choice(locations)
    organization1 = random.choice(organizations)
    person1 = random.choice(persons)
    event1 = random.choice(events)

    news = f"A {event1} between {person1} and representatives from {organization1} took place in {location1}. "
    news += f"The discussion focused on relations with {location2}."
    return news

def main():
    """
    Main function to demonstrate the NER system.
    """
    news_article = generate_synthetic_news()
    print("News Article:", news_article)

    entities = extract_entities(news_article)
    print("\nExtracted Entities:")
    for entity, label in entities:
        print(f"- {entity}: {label}")

if __name__ == "__main__":
    main()